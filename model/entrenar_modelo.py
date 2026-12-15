# Script para volver a entrenar el modelo de la API.
# Es el mismo entrenamiento de mi proyecto Uptime Guard (notebook 03_Entrenamiento_Evaluacion).
# Crea en la carpeta model/: final_model.pkl, config_modelo.json y valores_tipicos.json
# Los datos están explicados en model/DATOS.md
#
# Se ejecuta desde la raíz del proyecto, con el entorno virtual activado:
#     python model/entrenar_modelo.py

import json
import pickle

import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.metrics import precision_score, recall_score
from sklearn.model_selection import StratifiedGroupKFold, cross_val_predict
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import FunctionTransformer, OneHotEncoder

# Ruta al train.csv del repositorio uptime-guard (cambiarla si está en otra carpeta)
RUTA_TRAIN = "../uptime-guard/data/train/train.csv"

target = "falla_30d"

features_num = ["smart_1_raw", "smart_5_raw", "smart_9_raw", "smart_12_raw", "smart_193_raw",
                "smart_197_raw", "smart_198_raw", "delta_1", "delta_5", "delta_12", "delta_197",
                "delta7_5", "delta7_197", "capacidad_tb", "disco_nuevo"]
features_cat = ["fabricante", "datacenter"]

# Las variables con asimetría > 1 en train llevan logaritmo; el resto, solo la mediana
features_log = ["smart_1_raw", "smart_5_raw", "smart_12_raw", "smart_193_raw", "smart_197_raw",
                "smart_198_raw", "delta_1", "delta_5", "delta_12", "delta_197", "delta7_5",
                "delta7_197", "disco_nuevo"]
features_resto = ["smart_9_raw", "capacidad_tb"]


# 1. Cargo los datos
train_set = pd.read_csv(RUTA_TRAIN, low_memory = False)
print("Filas de train:", len(train_set))
print("Fallos:", train_set[target].sum())

X_train = train_set[features_num + features_cat]
y_train = train_set[target]


# 2. Pipeline: preprocesado + Random Forest con los mejores hiperparámetros del GridSearchCV
log_pipeline = Pipeline([("imputar", SimpleImputer(strategy = "median")),
                         ("log", FunctionTransformer(np.log1p, feature_names_out = "one-to-one"))])
resto_pipeline = Pipeline([("imputar", SimpleImputer(strategy = "median"))])

preprocesado = ColumnTransformer([("num_log", log_pipeline, features_log),
                                  ("num_resto", resto_pipeline, features_resto),
                                  ("cat", OneHotEncoder(handle_unknown = "ignore"), features_cat)])

rf = RandomForestClassifier(n_estimators = 300, max_depth = 12, min_samples_leaf = 5,
                            class_weight = None, random_state = 42, n_jobs = -1)

modelo = Pipeline([("preprocesado", preprocesado), ("modelo", rf)])


# 3. Umbrales del semáforo con validación cruzada agrupada por disco
# (un mismo disco nunca está a la vez en entrenamiento y en validación)
cv = StratifiedGroupKFold(n_splits = 5, shuffle = True, random_state = 42)
proba_cv = cross_val_predict(modelo, X_train, y_train, groups = train_set["serial_number"],
                             cv = cv, method = "predict_proba")[:, 1]

umbrales = []
for umbral in np.round(np.arange(0.1, 0.95, 0.05), 2):
    pred = (proba_cv >= umbral).astype(int)
    umbrales.append([umbral, recall_score(y_train, pred), precision_score(y_train, pred)])
umbrales = pd.DataFrame(umbrales, columns = ["umbral", "recall", "precision"])
print(umbrales)

# Vigilar: el umbral más alto que detecta al menos el 70 % de los fallos
# Sustituir: el umbral más bajo con al menos un 85 % de alarmas acertadas
umbral_vigilar = round(float(umbrales.loc[umbrales["recall"] >= 0.70, "umbral"].max()), 2)
umbral_sustituir = round(float(umbrales.loc[umbrales["precision"] >= 0.85, "umbral"].min()), 2)
print("Umbral vigilar:", umbral_vigilar)
print("Umbral sustituir:", umbral_sustituir)


# 4. Entreno el modelo final con todo train y lo guardo
modelo.fit(X_train, y_train)

with open("model/final_model.pkl", "wb") as archivo:
    pickle.dump(modelo, archivo)


# 5. Guardo la configuración y los valores típicos que usa predecir.py
config = {"features_num": features_num,
          "features_cat": features_cat,
          "umbral_vigilar": umbral_vigilar,
          "umbral_sustituir": umbral_sustituir}

with open("model/config_modelo.json", "w", encoding = "utf-8") as archivo:
    json.dump(config, archivo, indent = 2)

# Medianas de train para rellenar los datos que no envíe el usuario
medianas = {}
for col in features_num:
    medianas[col] = float(train_set[col].median())

valores_tipicos = {"medianas": medianas,
                   "fabricantes": sorted(train_set["fabricante"].dropna().unique().tolist()),
                   "datacenters": sorted(train_set["datacenter"].dropna().unique().tolist())}

with open("model/valores_tipicos.json", "w", encoding = "utf-8") as archivo:
    json.dump(valores_tipicos, archivo, indent = 2, ensure_ascii = False)

print("Modelo, configuración y valores típicos guardados en la carpeta model/")
