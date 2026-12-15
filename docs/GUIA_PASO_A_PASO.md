# Guía paso a paso: de cero a la API desplegada en Render

Esta guía explica **todos los pasos** para pasar de un ordenador sin nada instalado a tener la API de Uptime Guard funcionando, primero en local y después en una URL pública de Render. Está pensada para que cualquier persona del equipo, o del curso, pueda repetirla sin ayuda.

**Índice**

1. [Qué vamos a conseguir](#1-qué-vamos-a-conseguir)
2. [Requisitos previos](#2-requisitos-previos)
3. [Instalar Python 3.14](#3-instalar-python-314)
4. [Instalar y configurar Git](#4-instalar-y-configurar-git)
5. [Descargar el código (clonar el repositorio)](#5-descargar-el-código-clonar-el-repositorio)
6. [Crear y activar el entorno virtual](#6-crear-y-activar-el-entorno-virtual)
7. [Instalar las dependencias](#7-instalar-las-dependencias)
8. [Comprobar el modelo y ejecutar los tests](#8-comprobar-el-modelo-y-ejecutar-los-tests)
9. [Arrancar la API en local](#9-arrancar-la-api-en-local)
10. [Probar la API en local](#10-probar-la-api-en-local)
11. [Preparar el proyecto para el despliegue](#11-preparar-el-proyecto-para-el-despliegue)
12. [Desplegar en Render](#12-desplegar-en-render)
13. [Comprobar el despliegue](#13-comprobar-el-despliegue)
14. [Actualizar la API después de un cambio](#14-actualizar-la-api-después-de-un-cambio)
15. [El día de la presentación](#15-el-día-de-la-presentación)
16. [Problemas frecuentes y soluciones](#16-problemas-frecuentes-y-soluciones)

---

## 1. Qué vamos a conseguir

Al final de la guía tendremos:

- La API corriendo en nuestro ordenador en `http://127.0.0.1:5000`.
- Las 40 pruebas automáticas pasando.
- La misma API publicada en Render en una URL del tipo `https://<nombre-del-servicio>.onrender.com`, accesible desde cualquier navegador.

Cómo funciona por dentro, en una línea: el cliente (navegador, `curl`, Postman) hace una petición HTTP → **Flask** recibe la petición en una ruta de `app.py` → la función `predecir()` de `model/predecir.py` valida los datos, completa los que faltan y se los pasa al **modelo de scikit-learn**, que ya está cargado en memoria → Flask devuelve el resultado en JSON. En Render, en lugar del servidor de desarrollo de Flask, la app la sirve **gunicorn**, un servidor preparado para producción.

## 2. Requisitos previos

| Qué | Para qué | Dónde |
|---|---|---|
| Cuenta de GitHub | Descargar el código y que Render lo lea | <https://github.com> |
| Cuenta de Render (gratis, sin tarjeta) | Publicar la API | <https://render.com> |
| Python **3.14** | Ejecutar la API | Apartado 3 |
| Git | Descargar el código y subir cambios | Apartado 4 |
| Un editor de código (recomendado: VS Code con la extensión *Python*) | Leer y editar el código | <https://code.visualstudio.com> |
| Una terminal | Escribir los comandos | Windows: PowerShell o Git Bash · macOS: Terminal · Linux: la terminal del sistema |

> **Convención de esta guía.** Cuando un comando es distinto según el sistema operativo, aparecen las variantes por separado. Si no se indica nada, el comando es igual en todos. Las líneas que empiezan por `#` dentro de los bloques de código son comentarios: no hace falta escribirlas.

## 3. Instalar Python 3.14

### ¿Por qué exactamente 3.14?

El modelo (`model/final_model.pkl`) se guardó con `pickle` usando **scikit-learn 1.9.1**. Un modelo guardado con pickle debe cargarse con la misma versión de scikit-learn, y `requirements.txt` fija versiones de librerías (numpy 2.5.3, pandas 3.0.5, scikit-learn 1.9.1) que necesitan un Python reciente. Usamos **Python 3.14** porque es la versión que Render instala por defecto en los servicios nuevos: así el entorno local y el de Render son el mismo.

### Windows

1. Entrar en <https://www.python.org/downloads/> y descargar el instalador de la última versión **3.14.x** para Windows.
2. Ejecutar el instalador y, **antes de pulsar *Install Now***, marcar la casilla **"Add python.exe to PATH"**. Si no se marca, la terminal no encontrará el comando `python`.
3. Al terminar, abrir una **nueva** ventana de PowerShell y comprobarlo:

   ```powershell
   py -3.14 --version
   # Python 3.14.x
   ```

### macOS

Opción A (instalador oficial):

1. Descargar el instalador de **Python 3.14.x para macOS** desde <https://www.python.org/downloads/> y ejecutarlo.
2. Comprobarlo en una terminal nueva:

   ```bash
   python3.14 --version
   ```

Opción B (Homebrew):

```bash
brew install python@3.14
python3.14 --version
```

### Linux (Ubuntu / Debian)

Si la distribución no trae Python 3.14, se puede instalar desde el repositorio *deadsnakes*:

```bash
sudo add-apt-repository ppa:deadsnakes/ppa
sudo apt update
sudo apt install python3.14 python3.14-venv
python3.14 --version
```

> **Alternativa en cualquier sistema:** con [uv](https://docs.astral.sh/uv/) se puede instalar Python con `uv python install 3.14`.

## 4. Instalar y configurar Git

1. Descargar Git desde <https://git-scm.com/downloads> e instalarlo con las opciones por defecto. En Windows instala también **Git Bash**, una terminal que acepta los mismos comandos que macOS y Linux. En macOS se puede instalar con `xcode-select --install` o `brew install git`.
2. Comprobar la instalación:

   ```bash
   git --version
   ```

3. Configurar nombre y correo (aparecen en cada commit). Conviene usar el mismo correo que la cuenta de GitHub:

   ```bash
   git config --global user.name "Nombre Apellido"
   git config --global user.email "tu-correo@ejemplo.com"
   ```

## 5. Descargar el código (clonar el repositorio)

1. Abrir la terminal y moverse a la carpeta donde queremos guardar el proyecto, por ejemplo:

   ```bash
   cd ~/Documents          # Windows (PowerShell): cd $HOME\Documents
   ```

2. Clonar el repositorio. Se crea la carpeta `Productivizacion` con todo el código y el historial de Git:

   ```bash
   git clone https://github.com/jaimeMatea/Productivizacion.git
   cd Productivizacion
   ```

3. Comprobar que estamos en la rama `main` y que está todo:

   ```bash
   git status
   # On branch main
   # Your branch is up to date with 'origin/main'.
   ```

Contenido del proyecto:

```
Productivizacion/
├── app.py                  la API Flask: rutas y manejo de errores
├── model/
│   ├── final_model.pkl     el modelo entrenado (9,2 MB)
│   ├── predecir.py         carga el modelo y valida/completa los datos
│   ├── config_modelo.json  variables que usa el modelo y umbrales del semáforo
│   ├── valores_tipicos.json valor típico de cada variable y categorías válidas
│   ├── ejemplos/           JSON de ejemplo para las peticiones POST
│   └── README.md           explicación del modelo
├── tests/                  pruebas automáticas (pytest)
├── scripts/probar_api.py   prueba todas las rutas contra una URL
├── frontend/               interfaz en Streamlit que llama a la API (opcional, apartado 13)
├── docs/                   esta documentación
├── requirements.txt        librerías necesarias, con su versión exacta
├── .python-version         versión de Python que usará Render
├── render.yaml             configuración del servicio en Render
└── .gitignore              archivos que Git no debe subir (.venv, __pycache__, .env...)
```

## 6. Crear y activar el entorno virtual

Un **entorno virtual** es una carpeta (`.venv`) con un Python y unas librerías propias del proyecto. Así las versiones de este proyecto no chocan con las de otros proyectos ni con las del sistema. La carpeta `.venv` **no se sube a GitHub** (está en `.gitignore`): cada persona crea la suya y Render crea la suya.

### 6.1 Crear el entorno (solo la primera vez)

Desde la carpeta `Productivizacion`:

| Sistema | Comando |
|---|---|
| Windows | `py -3.14 -m venv .venv` |
| macOS / Linux | `python3.14 -m venv .venv` |

### 6.2 Activar el entorno (cada vez que abramos una terminal nueva)

| Terminal | Comando |
|---|---|
| Windows PowerShell | `.venv\Scripts\Activate.ps1` |
| Windows CMD | `.venv\Scripts\activate.bat` |
| Windows Git Bash | `source .venv/Scripts/activate` |
| macOS / Linux | `source .venv/bin/activate` |

Sabremos que está activo porque el prompt de la terminal empieza por `(.venv)`. A partir de aquí, **dentro del entorno, el comando es siempre `python`** (también en macOS y Linux) y apunta al Python 3.14 del entorno:

```bash
python --version
# Python 3.14.x
```

> **Windows: "la ejecución de scripts está deshabilitada en este sistema".** PowerShell bloquea por defecto el script de activación. Se soluciona una sola vez con:
> ```powershell
> Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned
> ```
> y volviendo a ejecutar `.venv\Scripts\Activate.ps1`.

> **VS Code:** con la carpeta abierta, `Ctrl/Cmd + Shift + P` → *Python: Select Interpreter* → elegir el de `.venv`. Las terminales nuevas de VS Code activarán el entorno solas.

Para salir del entorno: `deactivate`.

## 7. Instalar las dependencias

Con el entorno **activado**:

1. Actualizar `pip`, el instalador de paquetes:

   ```bash
   python -m pip install --upgrade pip
   ```

2. Instalar todas las librerías con las versiones exactas:

   ```bash
   pip install -r requirements-dev.txt
   ```

   `requirements-dev.txt` instala lo de `requirements.txt` (**Flask**, **scikit-learn, pandas y numpy**, **gunicorn**) y además **pytest** para las pruebas. Render instala solo `requirements.txt`, porque en producción no hacen falta las pruebas. Tarda uno o dos minutos.

3. Comprobar que la versión de scikit-learn es la correcta:

   ```bash
   python -c "import sklearn, flask; print(sklearn.__version__)"
   # 1.9.1
   ```

### Cómo se generó `requirements.txt`

Con el entorno virtual activado y todo instalado, se "congelan" las versiones exactas de lo que hay en el entorno:

```bash
pip freeze > requirements.txt
```

Si alguien añade una librería nueva que necesita la API, tiene que añadirla con su versión exacta a `requirements.txt` y subir el archivo, porque Render instala **solo** lo que aparece en ese archivo. Las herramientas que solo se usan para desarrollar (como pytest) van en `requirements-dev.txt`.

## 8. Comprobar el modelo y ejecutar los tests

1. Prueba rápida del modelo, sin la API:

   ```bash
   python model/predecir.py
   ```

   Debe imprimir dos predicciones: un disco con valores típicos (`'riesgo': 0.035, 'decision': 'OK'`) y un disco con sectores dañados (`'riesgo': 0.826, 'decision': 'Sustituir'`).

2. Ejecutar todas las pruebas automáticas:

   ```bash
   python -m pytest
   ```

   Resultado esperado:

   ```
   tests/test_app.py ...................                [ 47%]
   tests/test_modelo.py .....................           [100%]
   ============== 40 passed in 2.00s ==============
   ```

   - `tests/test_modelo.py` comprueba el modelo: predicciones, valores no válidos, datos incoherentes, valores no finitos y el semáforo.
   - `tests/test_app.py` comprueba la API con el cliente de pruebas de Flask: cada ruta, los errores 400, 404, 405 y 500, y que las respuestas son JSON.

   Si algo falla, revisar el apartado [16](#16-problemas-frecuentes-y-soluciones) antes de seguir.

## 9. Arrancar la API en local

Con el entorno activado y desde la raíz del proyecto:

```bash
python app.py
```

Salida esperada:

```
 * Serving Flask app 'app'
 * Debug mode: on
 * Running on http://127.0.0.1:5000
Press CTRL+C to quit
```

- El modelo se carga **una sola vez**, al arrancar (cuando `app.py` importa `model.predecir`), no en cada petición.
- `debug=True` reinicia la API sola cada vez que guardamos un cambio y muestra errores detallados. Es solo para desarrollo.
- Para pararla: `Ctrl + C`.

Alternativa equivalente con el comando de Flask:

```bash
flask --app app run
```

> **macOS: "Address already in use" en el puerto 5000.** En macOS el *Receptor AirPlay* ocupa el puerto 5000. Se puede arrancar la API en otro puerto con `flask --app app run --port 5001` (y usar `http://127.0.0.1:5001` en las pruebas) o desactivar el Receptor AirPlay en *Ajustes del Sistema → General → AirDrop y Handoff*.

### (Opcional) Probar en local igual que en Render, con gunicorn

Solo en macOS y Linux (gunicorn no funciona en Windows):

```bash
gunicorn app:app --bind 127.0.0.1:8000 --workers 1 --threads 2
```

`app:app` significa "del archivo `app.py`, usa el objeto `app`". La API queda en `http://127.0.0.1:8000`.

## 10. Probar la API en local

Con la API arrancada, en **otra** terminal (con el entorno activado si vamos a usar Python).

### 10.1 Desde el navegador (rutas GET)

- <http://127.0.0.1:5000/> → descripción de la API y lista de rutas.
- <http://127.0.0.1:5000/health> → `"status": "ok"` y datos del modelo.
- <http://127.0.0.1:5000/predict/Seagate/192/10616> → parámetros en el path.
- <http://127.0.0.1:5000/predict?fabricante=Seagate&reasignados=192&pendientes=10616> → parámetros en la query.

### 10.2 Con curl (todas las rutas, también el POST)

`curl` viene instalado en macOS, Linux y Windows 10/11 (en PowerShell hay que escribir `curl.exe`).

```bash
curl http://127.0.0.1:5000/health

curl "http://127.0.0.1:5000/predict?fabricante=WDC&smart_197_raw=40&datacenter=phx1"

curl -X POST http://127.0.0.1:5000/predict \
     -H "Content-Type: application/json" \
     -d @model/ejemplos/disco_riesgo.json
```

En el POST, `-H "Content-Type: application/json"` le dice a la API que el cuerpo es JSON, y `-d @archivo.json` envía el contenido del archivo como cuerpo.

### 10.3 Con el script del proyecto (todas las rutas de una vez)

```bash
python scripts/probar_api.py
```

Hace 10 peticiones (rutas correctas y errores esperados) y muestra si cada una devuelve el código HTTP esperado:

```
Probando http://127.0.0.1:5000

OK    GET  /                                                               200  0.02s  Uptime Guard API
OK    GET  /health                                                         200  0.00s  status: ok
OK    GET  /predict/Seagate/192/10616                                      200  0.03s  riesgo 0.769 -> Sustituir
OK    GET  /predict?fabricante=Seagate&reasignados=192&pendientes=10616    200  0.02s  riesgo 0.769 -> Sustituir
OK    GET  /predict?fabricante=WDC&smart_197_raw=40&datacenter=phx1        200  0.02s  riesgo 0.45 -> Vigilar
OK    POST /predict                                                        200  0.02s  riesgo 0.826 -> Sustituir
OK    POST /predict                                                        200  0.03s  0.035 OK, 0.769 Sustituir
OK    GET  /predict/Apple/120/40                                           400  0.00s  error: Valor no válido para fabricante: Apple...
OK    POST /predict                                                        400  0.00s  error: Variables desconocidas: color...
OK    GET  /no-existe                                                      404  0.00s  error: Ruta no encontrada...

Todo correcto
```

### 10.4 Con Postman o Thunder Client (extensión de VS Code)

1. Crear una petición nueva, elegir el método (`GET` o `POST`) y escribir la URL.
2. Para el POST: pestaña **Body → raw → JSON** y pegar, por ejemplo, `{"fabricante": "Seagate", "smart_5_raw": 192, "smart_197_raw": 10616}`.
3. *Send*.

Todos los ejemplos con sus respuestas están en [`EJEMPLOS.md`](EJEMPLOS.md).

## 11. Preparar el proyecto para el despliegue

Render construye la API a partir del código que hay en GitHub, así que todo lo necesario tiene que estar subido a la rama `main`. Estos son los archivos que intervienen en el despliegue y por qué:

| Archivo | Para qué lo usa Render |
|---|---|
| `requirements.txt` | En la fase de *build* ejecuta `pip install -r requirements.txt`. Debe incluir **gunicorn**. |
| `.python-version` | Contiene `3.14`. Render instala la última versión 3.14.x, la misma que usamos en local. |
| `app.py` | Contiene el objeto `app` que arranca gunicorn (`gunicorn app:app`). |
| `model/final_model.pkl` y los JSON | El modelo y su configuración. Deben estar en el repositorio: Render no tiene otra forma de obtenerlos. |
| `render.yaml` | Opcional: describe el servicio para crearlo automáticamente como *Blueprint* (apartado 12.3). |

Contenido de `render.yaml`:

```yaml
services:
  - type: web
    name: uptime-guard-api
    runtime: python
    plan: free
    region: frankfurt
    branch: main
    buildCommand: pip install -r requirements.txt
    startCommand: gunicorn app:app --bind 0.0.0.0:$PORT --workers 1 --threads 2 --timeout 120
    healthCheckPath: /health
    autoDeployTrigger: commit
```

Explicación del comando de arranque:

- `gunicorn app:app`: sirve el objeto `app` del archivo `app.py`.
- `--bind 0.0.0.0:$PORT`: escucha en el puerto que asigna Render (variable de entorno `PORT`) y en todas las interfaces, no solo en `127.0.0.1`. Si no, Render no puede enviarle tráfico.
- `--workers 1 --threads 2`: un proceso con dos hilos. Cada proceso carga su propia copia del modelo (unos 180 MB de RAM) y el plan gratuito tiene 512 MB, así que un solo proceso es lo más seguro.
- `--timeout 120`: el plan gratuito tiene 0,1 CPU; cargar pandas, scikit-learn y el modelo tarda bastante más que en local, y con el tiempo por defecto (30 s) gunicorn podría matar el proceso mientras arranca.

Antes de desplegar, comprobar que `main` en GitHub tiene la última versión:

```bash
git checkout main
git pull
python -m pytest
```

## 12. Desplegar en Render

### 12.1 Crear la cuenta y conectar GitHub

1. Entrar en <https://render.com> y pulsar **Get Started**. Registrarse con **GitHub** es lo más cómodo, porque así Render ya puede leer los repositorios.
2. Si Render pide permisos sobre GitHub, se puede dar acceso a **todos** los repositorios o **solo** a `Productivizacion`.

> **¿Quién del equipo despliega?** El repositorio es de la cuenta `jaimeMatea`, pero **lo ha desplegado Alejandra con su propia cuenta de Render**. Como el repositorio es **público**, Render puede leerlo sin conectar ninguna cuenta de GitHub: basta con la opción **Public Git Repository** y pegar `https://github.com/jaimeMatea/Productivizacion`. La contrapartida es que Render no recibe avisos de GitHub, así que **no despliega solo** después de cada merge: los despliegues nuevos se lanzan a mano (apartado 14). Si quien despliega es el propietario del repositorio y conecta su GitHub, Render sí despliega solo en cada push a `main`.

### 12.2 Opción A (la que usamos): crear el Web Service a mano

1. En el panel (*Dashboard*) pulsar **+ New → Web Service**.
2. Elegir la pestaña **Public Git Repository**, pegar `https://github.com/jaimeMatea/Productivizacion` y pulsar **Connect**. (Si el repositorio es tuyo y has conectado GitHub, también puedes elegirlo en la lista de *Git Provider*.)
3. Rellenar el formulario:

   | Campo | Valor |
   |---|---|
   | **Name** | `uptime-guard-api`. Forma parte de la URL; si está cogido, Render añade un sufijo. |
   | **Language** | `Python 3` |
   | **Branch** | `main` |
   | **Region** | `Frankfurt (EU Central)`, la más cercana |
   | **Root Directory** | vacío (el código está en la raíz del repositorio) |
   | **Build Command** | `pip install -r requirements.txt` |
   | **Start Command** | `gunicorn app:app --bind 0.0.0.0:$PORT --workers 1 --threads 2 --timeout 120` |
   | **Instance Type** | **Free** |

4. En **Advanced** (opcional, recomendable):
   - **Health Check Path:** `/health`. Render llama a esta ruta para saber si la API está viva antes de darla por desplegada.
   - No hace falta ninguna variable de entorno: la versión de Python sale de `.python-version`. Si se prefiere fijarla en Render, añadir `PYTHON_VERSION` con una versión **completa**, por ejemplo `3.14.10`; en esta variable no vale solo `3.14`.

5. Pulsar **Create Web Service**.

### 12.3 Opción B: crear el servicio con el Blueprint (`render.yaml`)

1. En el panel, **New → Blueprint**.
2. Elegir el repositorio `jaimeMatea/Productivizacion`.
3. Render lee `render.yaml`, muestra el servicio `uptime-guard-api` que va a crear y pide confirmación: **Apply**.

El resultado es el mismo que en la opción A, pero la configuración queda guardada en el repositorio y versionada con Git. Nosotros creamos el servicio a mano desde el repositorio público (opción A) y dejamos `render.yaml` como documentación de la configuración, por si el propietario del repositorio prefiere crearlo como Blueprint desde su cuenta.

### 12.4 Seguir el despliegue en los logs

Render abre la pestaña **Logs** y se ven dos fases:

1. **Build:** clona el repositorio, instala Python 3.14.x y ejecuta `pip install -r requirements.txt`. Tarda unos minutos la primera vez.
2. **Deploy:** ejecuta el *Start Command*. En los logs aparece gunicorn arrancando (`Listening at: http://0.0.0.0:...`) y, cuando el health check responde, Render marca el servicio como **Live**.

La URL pública aparece arriba, debajo del nombre del servicio, con el formato `https://uptime-guard-api.onrender.com` (o con un sufijo si el nombre estaba cogido). **Esa es la URL que hay que entregar** y poner en el `README.md`.

## 13. Comprobar el despliegue

1. Abrir en el navegador:
   - `https://uptime-guard-api.onrender.com/` → debe mostrar la descripción de la API.
   - `https://uptime-guard-api.onrender.com/health` → `"status": "ok"`.
2. Probar todas las rutas desde nuestro ordenador con el script:

   ```bash
   python scripts/probar_api.py https://uptime-guard-api.onrender.com
   ```

   Debe terminar en `Todo correcto`. Si el servicio estaba dormido, la primera petición tarda alrededor de un minuto. Es normal en el plan gratuito.
3. Probar el POST con curl:

   ```bash
   curl -X POST https://uptime-guard-api.onrender.com/predict \
        -H "Content-Type: application/json" \
        -d @model/ejemplos/varios_discos.json
   ```

   En PowerShell, sin curl:

   ```powershell
   Invoke-RestMethod -Method Post -Uri "https://uptime-guard-api.onrender.com/predict" `
       -ContentType "application/json" `
       -Body '{"fabricante":"Seagate","smart_5_raw":192,"smart_197_raw":10616}'
   ```

4. (Opcional) Usar el frontend de Streamlit contra la API de Render. El frontend lee la URL de la variable de entorno `API_URL` (por defecto, la API local):

   ```bash
   pip install -r frontend/requirements.txt
   API_URL=https://uptime-guard-api.onrender.com streamlit run frontend/app_streamlit.py
   # Windows PowerShell:
   # $env:API_URL = "https://uptime-guard-api.onrender.com"; streamlit run frontend/app_streamlit.py
   ```

## 14. Actualizar la API después de un cambio

El flujo de trabajo con Git está detallado en [`GIT.md`](GIT.md). En resumen:

1. Crear una rama, hacer el cambio, pasar los tests (`python -m pytest`) y hacer commit.
2. Subir la rama (`git push -u origin <rama>`) y abrir un *pull request* en GitHub.
3. Cuando el pull request se fusiona en `main`, hay que publicar la versión nueva en Render. Nuestro servicio se creó con *Public Git Repository*, así que se hace **a mano**: en el servicio, **Manual Deploy → Deploy latest commit**. En los logs se ve el nuevo build, y en **Events** el commit de `main` que se ha desplegado.
4. Si el servicio estuviera conectado a GitHub (cuenta del propietario del repositorio), Render lo detectaría y **volvería a desplegar solo** (*auto-deploy*).

## 15. El día de la presentación

- **Comprobad que está publicada la última versión de `main`:** en Render → **Events**, el último despliegue debe ser el del último merge. Si no, **Manual Deploy → Deploy latest commit** (tarda unos minutos).
- **El plan gratuito se duerme** tras 15 minutos sin peticiones, y la primera petición después tarda alrededor de un minuto en "despertarlo". **5 minutos antes** de presentar, ejecutad `python scripts/probar_api.py https://uptime-guard-api.onrender.com` o abrid `/health` en el navegador, y dejad una pestaña abierta.
- **Llevad un vídeo de respaldo** grabado con la API funcionando: navegador con `/`, `/health`, una ruta con path, otra con query, y el POST desde Postman o curl. Se puede grabar con *Win + Alt + R* (Xbox Game Bar, Windows), *Cmd + Shift + 5* (macOS) u OBS.
- Tened preparadas en una nota las URLs y los comandos de la demo (están en [`EJEMPLOS.md`](EJEMPLOS.md)) para copiarlos sin teclear.
- El plan gratuito incluye 750 horas de servicio al mes por cuenta, más que suficiente para un proyecto así.

## 16. Problemas frecuentes y soluciones

| Problema | Causa | Solución |
|---|---|---|
| `python` / `py` no se reconoce como comando (Windows) | Python no está en el PATH | Reinstalar marcando "Add python.exe to PATH", o usar `py -3.14` |
| "La ejecución de scripts está deshabilitada" al activar `.venv` | Política de PowerShell | `Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned` |
| `ERROR: No matching distribution found for scikit-learn==1.9.1` (o numpy, pandas) | El entorno virtual se creó con un Python antiguo | Borrar `.venv`, comprobar `python3.14 --version` y crear el entorno de nuevo con Python 3.14 |
| `InconsistentVersionWarning` o error al cargar `final_model.pkl` | scikit-learn de otra versión | `pip install scikit-learn==1.9.1` (o reinstalar con `pip install -r requirements.txt`) |
| `ModuleNotFoundError: No module named 'model'` al ejecutar los tests o la app | Se ejecuta desde otra carpeta | Ejecutar los comandos desde la **raíz** del proyecto (donde está `app.py`) |
| `Address already in use` (macOS) | AirPlay ocupa el puerto 5000 | `flask --app app run --port 5001` |
| Render: `gunicorn: command not found` | Falta gunicorn en `requirements.txt` | Añadirlo (`pip install gunicorn` + `pip freeze > requirements.txt`) y subir el cambio |
| Render: `Failed to find attribute 'app'` o `ModuleNotFoundError` | *Start Command* o *Root Directory* incorrectos | Start Command `gunicorn app:app ...` y Root Directory vacío |
| Render: "No open ports detected" | gunicorn escucha en `127.0.0.1` o en otro puerto | Incluir `--bind 0.0.0.0:$PORT` en el *Start Command* |
| Render: el servicio se reinicia con "Out of memory" | Varios workers cargando el modelo en 512 MB | `--workers 1` |
| Render: la primera petición tarda ~1 minuto o el navegador muestra una pantalla de carga | El servicio estaba dormido (plan gratuito) | Esperar; despertarlo antes de la presentación |
| La URL de Render devuelve `404` en JSON | La ruta no existe (p. ej. una errata) | Abrir `/` para ver las rutas disponibles |
