# Productivización · Uptime Guard API

API REST en **Flask** que usa un modelo de Machine Learning para predecir el **riesgo de que un disco duro de un centro de datos falle en los próximos 30 días**. La API devuelve una puntuación de riesgo (0 a 1) y una decisión de semáforo: `Sustituir`, `Vigilar` u `OK`.

- **URL pública (Render):** <https://uptime-guard-api.onrender.com> · prueba rápida: [`/health`](https://uptime-guard-api.onrender.com/health) · [`/predict/Seagate/192/10616`](https://uptime-guard-api.onrender.com/predict/Seagate/192/10616)
[![tests](https://github.com/Sheilalbgar/uptime-guard-api/actions/workflows/tests.yml/badge.svg)](https://github.com/Sheilalbgar/uptime-guard-api/actions/workflows/tests.yml)

- **Modelo:** Random Forest (scikit-learn) entrenado con datos SMART públicos de [Backblaze Drive Stats](https://www.backblaze.com/cloud-storage/resources/hard-drive-test-data). No contiene datos personales. Detalles en [`model/README.md`](model/README.md); datos exactos y cómo volver a entrenar en [`model/DATOS.md`](model/DATOS.md).

## Equipo

| Integrante | GitHub |
|---|---|
| Jaime Matea Polo | [@jaimeMatea](https://github.com/jaimeMatea) |
| Sheila Albarrán García | [@Sheilalbgar](https://github.com/Sheilalbgar) |
| Patricio M. Artaza | [@Patricio-M-Artaza](https://github.com/Patricio-M-Artaza) |
| Alejandra Velasco Sánchez-Villares | [@AlejandraVelascoSanchezVillares](https://github.com/AlejandraVelascoSanchezVillares) |

## Rutas

| Método | Ruta | Parámetros | Qué hace |
|---|---|---|---|
| GET | `/` | – | Descripción de la API y lista de rutas |
| GET | `/health` | – | Estado del servicio (`"status": "ok"`) y datos del modelo |
| GET | `/predict/<fabricante>/<reasignados>/<pendientes>` | **Path** | Predicción con las 3 variables clave. Ej.: `/predict/Seagate/192/10616` |
| GET | `/predict?...` | **Query** | Predicción con cualquiera de las 17 variables. Ej.: `/predict?fabricante=Seagate&reasignados=192&pendientes=10616` |
| POST | `/predict` | **Cuerpo JSON** | Un disco `{"smart_5_raw": 192, ...}` o varios `{"discos": [{...}, {...}]}` |

Respuesta de una predicción:

```json
{"riesgo": 0.769, "decision": "Sustituir", "datos_usados": {"smart_5_raw": 192.0, "smart_197_raw": 10616.0, "...": "..."}}
```

Las variables que no se envían se rellenan con su valor típico. Los datos no válidos devuelven un **400** con un mensaje claro. Las rutas inexistentes devuelven un **404** y los métodos no permitidos un **405**, siempre en JSON.

## Ejecutar en local (resumen)

Requiere **Python 3.14**, la misma versión que usa Render (el modelo se guardó con scikit-learn 1.9.1, fijada en `requirements.txt`).

```bash
git clone https://github.com/Sheilalbgar/uptime-guard-api.git
cd uptime-guard-api
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements-dev.txt   # producción + pytest
python -m pytest                   # 40 pruebas
python app.py                      # http://127.0.0.1:5000
python scripts/probar_api.py       # en otra terminal: prueba todas las rutas
```

`requirements.txt` tiene solo lo que necesita la API en producción (es lo que instala Render) y `requirements-dev.txt` añade pytest para las pruebas.

La guía completa, paso a paso, desde instalar Python hasta desplegar en Render está en [`docs/GUIA_PASO_A_PASO.md`](docs/GUIA_PASO_A_PASO.md).

### Frontend (opcional)

`frontend/app_streamlit.py` es una interfaz en Streamlit que llama a la API. Lee la URL de la variable de entorno `API_URL` (por defecto, la API local):

```bash
pip install -r frontend/requirements.txt
streamlit run frontend/app_streamlit.py                    # contra la API local
API_URL=https://uptime-guard-api.onrender.com streamlit run frontend/app_streamlit.py   # contra Render
```

## Despliegue

Desplegada en **Render** (Web Service, plan Free, Frankfurt) desde este repositorio público, rama `main`. Build: `pip install -r requirements.txt` · Start: `gunicorn app:app --bind 0.0.0.0:$PORT --workers 1 --threads 2 --timeout 120` · Health check: `/health`. Después de fusionar un PR en `main`, la versión nueva se publica con **Manual Deploy → Deploy latest commit**.

## Pruebas automáticas (CI)

Cada pull request a `main` ejecuta las 40 pruebas con GitHub Actions ([`.github/workflows/tests.yml`](.github/workflows/tests.yml)). La rama `main` está protegida: solo se cambia con pull request y si las pruebas pasan.

## Documentación

| Documento | Contenido |
|---|---|
| [`docs/GUIA_PASO_A_PASO.md`](docs/GUIA_PASO_A_PASO.md) | Instrucciones detalladas desde cero hasta la API desplegada en Render |
| [`docs/EJEMPLOS.md`](docs/EJEMPLOS.md) | Ejemplos de peticiones y respuestas reales (casos correctos y errores) |
| [`docs/DOCUMENTACION_TECNICA.md`](docs/DOCUMENTACION_TECNICA.md) | Resumen técnico: arquitectura, modelo, endpoints, errores y despliegue |
| [`docs/GIT.md`](docs/GIT.md) | Cómo hemos trabajado con Git y GitHub: ramas, commits y pull requests |
| [`model/README.md`](model/README.md) | El modelo: datos, variables, umbrales y resultados |
| [`model/DATOS.md`](model/DATOS.md) | Datos exactos del entrenamiento y cómo volver a entrenar el modelo |

## Estructura

```
## In short (English)

Team project: a Flask REST API that serves the Uptime Guard model (a Random Forest that predicts whether a hard drive will fail within the next 30 days) and returns a risk score and a traffic-light decision: Replace, Watch or OK. It is deployed on Render. My part was the model package (`model/`): the prediction functions, input validation that rejects impossible drives with a clear 400 error, and their pytest tests. In this fork I also added the training script with the exact data reference, separate production and development requirements, GitHub Actions running the 40 tests on every pull request, and branch protection on main.

uptime-guard-api/
├── app.py                  API Flask (rutas y manejo de errores)
├── model/
│   ├── final_model.pkl     modelo entrenado (Random Forest en un Pipeline de scikit-learn)
│   ├── entrenar_modelo.py  vuelve a entrenar el modelo desde train.csv
│   ├── predecir.py         carga el modelo al arrancar y valida/completa los datos
│   ├── config_modelo.json  variables y umbrales del semáforo
│   ├── valores_tipicos.json
│   └── ejemplos/           JSON de ejemplo para el POST
├── tests/                  pruebas con pytest (API y modelo)
├── scripts/probar_api.py   prueba todas las rutas contra una URL (local o Render)
├── frontend/               interfaz en Streamlit que llama a la API (con su propio requirements.txt)
├── docs/                   documentación del proyecto
├── requirements.txt        dependencias de producción con versión exacta
├── requirements-dev.txt    lo anterior + pytest
├── .github/workflows/      pruebas automáticas en cada pull request
├── .python-version         versión de Python para Render (3.14)
└── render.yaml             configuración del servicio en Render
```
