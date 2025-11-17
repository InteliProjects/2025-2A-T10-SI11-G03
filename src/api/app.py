from flask import Flask, request, jsonify
import pandas as pd
import numpy as np
import re
import nltk
from sklearn.feature_extraction.text import TfidfVectorizer
import geopandas as gpd
from unidecode import unidecode
from tqdm import tqdm
import geobr
import joblib

# ===================== Configurações iniciais =====================
tqdm.pandas()
nltk.download('stopwords')
from nltk.corpus import stopwords

app = Flask(__name__)

# ===================== Pré-carregar municípios do IBGE =====================
muni = geobr.read_municipality(year=2020, simplified=True).to_crs(4326).copy()
muni["lat"] = muni.geometry.centroid.y
muni["lon"] = muni.geometry.centroid.x

def norm(x):
    if pd.isna(x): return np.nan
    return unidecode(str(x)).strip().upper()

muni["CITY_NORM"] = muni["name_muni"].apply(norm)
muni["UF_NORM"]   = muni["abbrev_state"].apply(norm)
muni["KEY_CITY_UF"] = muni["CITY_NORM"] + " - " + muni["UF_NORM"]

dict_cityuf_to_lat = dict(zip(muni["KEY_CITY_UF"], muni["lat"]))
dict_cityuf_to_lon = dict(zip(muni["KEY_CITY_UF"], muni["lon"]))
dict_city_to_lat   = muni.groupby("CITY_NORM")["lat"].first().to_dict()
dict_city_to_lon   = muni.groupby("CITY_NORM")["lon"].first().to_dict()

def make_key(city, uf):
    c = norm(city)
    u = norm(str(uf)) if uf is not None else None
    if pd.isna(c): return np.nan, c
    if uf is not None and pd.notna(u):
        return f"{c} - {u}", c
    return np.nan, c

def map_coords(row, key_col, city_norm_col):
    key = row[key_col]
    city_norm = row[city_norm_col]
    if pd.notna(key) and key in dict_cityuf_to_lat:
        return dict_cityuf_to_lat[key], dict_cityuf_to_lon[key]
    if pd.notna(city_norm) and city_norm in dict_city_to_lat:
        return dict_city_to_lat[city_norm], dict_city_to_lon[city_norm]
    return np.nan, np.nan

def limpar_texto(texto):
    if not isinstance(texto, str):
        return ""
    texto = texto.lower()
    texto = re.sub(r'[^a-zà-ú\s]', '', texto)
    stopwords_pt = set(stopwords.words('portuguese'))
    return ' '.join([p for p in texto.split() if p not in stopwords_pt])

# ===================== Carregar CSV de referência =====================
df_ref = pd.read_csv("dados_modelados.csv")
df_ref.columns = [c.lower() for c in df_ref.columns]
colunas_modelo = [c for c in df_ref.columns if c != "fraude"]

# ===================== Carregar modelo =====================
modelo = joblib.load("../modelo/svm_model_2.pkl")

# ===================== Ajustar TF-IDF com base no dataset =====================
tfidf = TfidfVectorizer(max_features=50)
if 'observacao_art' in df_ref.columns:
    tfidf.fit(df_ref['observacao_art'].fillna('').astype(str))

# ===================== Função principal de processamento =====================
def preprocess_json(data):
    df = pd.DataFrame([data])
    df.columns = [c.lower() for c in df.columns]

    # ====== Normalização e chaves ======
    keys_prof = df.progress_apply(lambda r: make_key(r.get("cidade_prof"), r.get("uf_prof")), axis=1)
    df["key_cityuf_prof"] = [kp[0] for kp in keys_prof]
    df["city_prof_norm"]  = [kp[1] for kp in keys_prof]

    keys_obra = df.progress_apply(lambda r: make_key(r.get("cidade_obra"), r.get("uf_prof")), axis=1)
    df["key_cityuf_obra"] = [ko[0] for ko in keys_obra]
    df["city_obra_norm"]  = [ko[1] for ko in keys_obra]

    # ====== Coordenadas ======
    df[["lat_prof", "lon_prof"]] = df.progress_apply(
        lambda r: map_coords(r, "key_cityuf_prof", "city_prof_norm"), axis=1, result_type="expand"
    )
    df[["lat_obra", "lon_obra"]] = df.progress_apply(
        lambda r: map_coords(r, "key_cityuf_obra", "city_obra_norm"), axis=1, result_type="expand"
    )

    # ====== Distância Haversine ======
    R = 6371.0088
    lat1, lon1 = np.radians(df["lat_prof"].astype(float)), np.radians(df["lon_prof"].astype(float))
    lat2, lon2 = np.radians(df["lat_obra"].astype(float)), np.radians(df["lon_obra"].astype(float))
    dlat, dlon = lat2 - lat1, lon2 - lon1
    a = np.sin(dlat / 2.0) ** 2 + np.cos(lat1) * np.cos(lat2) * np.sin(dlon / 2.0) ** 2
    c = 2 * np.arctan2(np.sqrt(a), np.sqrt(1 - a))
    df["distancia_km"] = R * c
    df.loc[(df["lat_prof"].isna()) | (df["lat_obra"].isna()), "distancia_km"] = np.nan

    # ====== Seleção de features relevantes ======
    colunas_necessarias = [
        'nr_art', 'unidade_gre_prof', 'unidade_gre_obra', 'uf_prof', 'cidade_prof', 'cidade_obra',
        'titulo_principal', 'tipo_art', 'atividades', 'obra_serv', 'observacao_art', 'distancia_km'
    ]
    df = df[[c for c in colunas_necessarias if c in df.columns]].copy()

    # ====== One-hot encoding ======
    categoricas = ['tipo_art','unidade_gre_prof','unidade_gre_obra','titulo_principal','atividades','obra_serv']
    df_encoded = pd.get_dummies(df, columns=[c for c in categoricas if c in df.columns], dtype=int)

    # ====== Normalização da distância ======
    if "distancia_km" in df_encoded.columns:
        df_encoded["distancia_km"] = np.where(
            df_encoded["distancia_km"] >= 150, 1, df_encoded["distancia_km"] / 150
        )

    # ====== TF-IDF na observação ======
    if "observacao_art" in df_encoded.columns:
        df_encoded["observacao_art"] = df_encoded["observacao_art"].apply(limpar_texto)
        tfidf_matrix = tfidf.transform(df_encoded["observacao_art"])
        df_encoded["observacao_art"] = tfidf_matrix.mean(axis=1).A1

    # ====== Reindexar com base nas colunas do modelo (800+) ======
    df_encoded = df_encoded.reindex(columns=colunas_modelo, fill_value=0)

    return df_encoded

# ===================== Rota principal =====================
@app.route("/pipeline", methods=["POST"])
def pipeline():
    data = request.get_json()
    if not data:
        return jsonify({"erro": "JSON inválido"}), 400

    try:
        X_input = preprocess_json(data)

        # ====== Predição ======
        pred = modelo.predict(X_input)[0]
        if hasattr(modelo, "predict_proba"):
            prob = float(modelo.predict_proba(X_input)[0][1])
        else:
            prob = None

        # ====== Montar resposta ======
        response = data.copy()
        response["fraude"] = str(int(pred))
        response["prob"] = f"{prob:.2f}" if prob is not None else None

        return jsonify(response)

    except Exception as e:
        return jsonify({"erro": str(e)}), 500

# ===================== Health check =====================
@app.route("/", methods=["GET"])
def health_check():
    return "API de previsão está funcionando com sucesso!"

if __name__ == "__main__":
    app.run(debug=True)
