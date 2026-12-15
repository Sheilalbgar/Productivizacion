# Cómo hemos trabajado con Git y GitHub

Este documento explica en detalle cómo ha trabajado el equipo con Git y GitHub en el proyecto: cómo se creó y configuró el repositorio, qué ramas se usaron y para qué, cada commit, cada *pull request* y los comandos que hay detrás de cada paso. Todos los datos (hashes, fechas, autores y mensajes) salen del historial real del repositorio <https://github.com/jaimeMatea/Productivizacion>.

> Las líneas **Evidencia** enlazan a la página de GitHub donde se puede comprobar cada paso.

**Índice**

1. [Resumen](#1-resumen)
2. [Equipo y reparto del trabajo](#2-equipo-y-reparto-del-trabajo)
3. [Creación y configuración del repositorio](#3-creación-y-configuración-del-repositorio)
4. [Estrategia de ramas](#4-estrategia-de-ramas)
5. [Historia del proyecto paso a paso](#5-historia-del-proyecto-paso-a-paso)
6. [Pull requests](#6-pull-requests)
7. [Registro completo de commits](#7-registro-completo-de-commits)
8. [Cómo se hace cada cosa: comandos y pantallas](#8-cómo-se-hace-cada-cosa-comandos-y-pantallas)
9. [Integración con Render](#9-integración-con-render)
10. [Qué mejoraríamos](#10-qué-mejoraríamos)
11. [Chuleta de comandos](#11-chuleta-de-comandos)

---

## 1. Resumen

| | |
|---|---|
| Repositorio | `jaimeMatea/Productivizacion` (público) |
| Rama principal | `main`: siempre estable, es la que despliega Render |
| Ramas de trabajo | `feature/modelo`, `feature/api-flask` (en un *fork*), `fix/validar-coherencia`, `branch_jaime`, `feature/despliegue-docs` |
| Pull requests | #1 a #6 fusionados, #7 con el despliegue y la documentación |
| Forma de integrar | *Merge commit* (botón **Merge pull request** de GitHub) |
| Revisión | `CODEOWNERS` asigna a @jaimeMatea como revisor de todos los PR |
| Periodo | Del 1 al 7 de diciembre de 2026 |

Grafo real del historial (`git log --graph --oneline --all`):

```
*   43fcd9f Merge pull request #6 from jaimeMatea/branch_jaime
|\
| * 15d025f update                                          (Jaime)
* | 9ced108 Merge pull request #5 from jaimeMatea/branch_jaime
|\|
| * e0843af update                                          (Jaime)
* | b455547 Merge pull request #4 from jaimeMatea/branch_jaime
|\|
| * 728f966 updates                                         (Jaime)
|/
* 287e3a6 Add CODEOWNERS file with jaimeMatea as owner      (Jaime, web)
*   21670b3 Merge pull request #3 from jaimeMatea/fix/validar-coherencia
|\
| * 87f7458 fix/validar_coherencia_de_los_datos_del_disco   (Sheila)
|/
* b6e49da update                                            (Jaime)
*   c5068bc Merge pull request #2 from Patricio-M-Artaza/feature/api-flask
|\
| * 5f5a9a2 Agrego requirements.txt                         (Patricio)
| * 039ad68 Agrego comentarios a app.py                     (Patricio)
| * 0bc01ca Agrego API Flask con rutas /health y /predict   (Patricio)
* | 89f9e6b update                                          (Jaime)
|/
*   e46fec7 Merge pull request #1 from jaimeMatea/feature/modelo
|\
| * 854d7ad add/funcion_predecir_ejemplos_y_tests           (Sheila)
| * 1478564 add/modelo_uptime_guard_y_configuracion         (Sheila)
|/
* fb5b488 Update README.md                                  (Jaime, web)
* a238194 Initial commit                                    (Jaime, web)
```

> **Evidencia:** el mismo grafo dibujado por GitHub en [Insights → Network](https://github.com/jaimeMatea/Productivizacion/network).

## 2. Equipo y reparto del trabajo

| Integrante | Usuario de GitHub | Responsabilidad | Ramas | PR |
|---|---|---|---|---|
| Jaime Matea Polo | `jaimeMatea` | Propietario del repositorio, integración, rutas query y POST, manejo de errores del POST, tests de la API, `CODEOWNERS`, `.gitignore`, frontend en Streamlit | `branch_jaime` | #4, #5, #6 (y fusión de #3) |
| Sheila Albarrán García | `Sheilalbgar` | Modelo de ML (Uptime Guard), `predecir.py`, ejemplos JSON, tests del modelo, validación de coherencia | `feature/modelo`, `fix/validar-coherencia` | #1, #3 |
| Patricio M. Artaza | `Patricio-M-Artaza` (commits como `PMA`) | Primera versión de la API Flask (`/health` y `/predict` por path), `requirements.txt` | `feature/api-flask` (en su *fork*) | #2 |
| Alejandra Velasco Sánchez-Villares | `AlejandraVelascoSanchezVillares` | Despliegue en Render (con su cuenta), errores en JSON, ruta `/`, query con todas las variables, lotes por POST, documentación y presentación | `feature/despliegue-docs` | #7 |

## 3. Creación y configuración del repositorio

### 3.1 Creación (1 de diciembre)

Jaime creó el repositorio desde la web de GitHub: **New repository** → nombre `Productivizacion` → **Public** → *Add a README file*. GitHub generó el primer commit:

| Commit | Fecha | Autor | Mensaje |
|---|---|---|---|
| `a238194` | 01/12 16:59 | jaimeMatea | Initial commit |
| `fb5b488` | 01/12 17:00 | jaimeMatea | Update README.md (editado desde la web) |

Los commits hechos desde la web de GitHub se reconocen porque el correo del autor es `@users.noreply.github.com` y el *committer* es `GitHub`. Los commits hechos en local llevan el correo configurado con `git config user.email`.

### 3.2 Colaboradores

Para que el resto del equipo pudiera crear ramas y fusionar pull requests en el repositorio, Jaime los invitó como colaboradores:

1. **Settings → Collaborators → Add people** → escribir el usuario de GitHub de cada integrante.
2. Cada integrante acepta la invitación desde el correo o desde <https://github.com/notifications>.

> **Evidencia:** los integrantes que han aportado commits aparecen en [Insights → Contributors](https://github.com/jaimeMatea/Productivizacion/graphs/contributors).

### 3.3 Clonar el repositorio

Cada integrante descargó el repositorio en su ordenador:

```bash
git clone https://github.com/jaimeMatea/Productivizacion.git
cd Productivizacion
git config user.name "Nombre Apellido"
git config user.email "correo@ejemplo.com"
```

### 3.4 `.gitignore`

Indica qué archivos no deben subirse nunca al repositorio. Lo empezó Patricio en su primer commit (`0bc01ca`) con `.venv/` y `__pycache__/`, y Jaime lo amplió en `e0843af` (PR #5):

```gitignore
.venv/            # entorno virtual: cada uno crea el suyo con requirements.txt
__pycache__/      # archivos compilados de Python
*.py[cod]
.pytest_cache/    # caché de pytest
.vscode/          # configuración local del editor
.env              # variables de entorno y secretos
.env.*
.DS_Store         # archivos del sistema (macOS / Windows)
Thumbs.db
```

### 3.5 `CODEOWNERS`

El 4 de diciembre Jaime añadió desde la web el archivo `.github/CODEOWNERS` (`287e3a6`):

```
* @jaimeMatea
```

Significa que @jaimeMatea es el responsable de **todos** los archivos (`*`). Cuando alguien abre un pull request, GitHub le asigna como revisor automáticamente. Si además se activa la protección de rama con *Require review from Code Owners* (apartado 10), ningún PR se puede fusionar sin su aprobación.

## 4. Estrategia de ramas

Seguimos un flujo sencillo de tipo *GitHub Flow*:

1. `main` es la rama estable: lo que hay en `main` funciona y es lo que se despliega en Render.
2. Cada tarea se hace en una **rama propia** creada desde la última versión de `main`.
3. Cuando la tarea está terminada y los tests pasan, se sube la rama y se abre un **pull request** hacia `main`.
4. Se revisa el PR, se fusiona con *Merge pull request* y la rama ya no se usa (se puede borrar).

Nombres de rama:

| Prefijo | Uso | Ejemplo |
|---|---|---|
| `feature/` | Funcionalidad nueva | `feature/modelo`, `feature/api-flask`, `feature/despliegue-docs` |
| `fix/` | Corrección de un problema | `fix/validar-coherencia` |
| `branch_<nombre>` | Rama personal de trabajo | `branch_jaime` |

Ramas del proyecto:

| Rama | Creada por | Desde | Para qué | PR |
|---|---|---|---|---|
| `feature/modelo` | Sheila | `fb5b488` | Añadir el modelo entrenado, su configuración, `predecir.py`, ejemplos y tests | #1 |
| `feature/api-flask` | Patricio, en su fork `Patricio-M-Artaza/Productivizacion` | `e46fec7` | Primera versión de la API Flask | #2 |
| `fix/validar-coherencia` | Sheila | `b6e49da` | Rechazar discos con datos imposibles | #3 |
| `branch_jaime` | Jaime | `287e3a6` | Manejo de errores en el POST, tests de la API, `.gitignore`, frontend en Streamlit | #4, #5 y #6 |
| `feature/new_validations_test-app_streamlit` | Jaime | `e0843af` | Apunta al mismo commit del frontend (`15d025f`) que entró con el PR #6 | – |
| `feature/despliegue-docs` | Alejandra | `43fcd9f` | Despliegue en Render, mejoras de errores y documentación | #7 |

## 5. Historia del proyecto paso a paso

### 5.1 Martes 1/12 · Repositorio inicial

Jaime crea el repositorio con un `README.md` (apartado 3.1).

### 5.2 Miércoles 2/12 · Sheila añade el modelo (`feature/modelo` → PR #1)

El modelo viene del proyecto de Sheila, Uptime Guard. Lo incorporó en una rama propia con dos commits separados: primero los artefactos del modelo y después el código que los usa.

```bash
git checkout main
git pull                                   # partir de la última versión de main
git checkout -b feature/modelo             # crear la rama y cambiarse a ella

# Commit 1: el modelo y su configuración
git add model/final_model.pkl model/config_modelo.json model/valores_tipicos.json
git commit -m "add/modelo_uptime_guard_y_configuracion"

# Commit 2: la función de predicción, los ejemplos y los tests
git add model/predecir.py model/__init__.py model/README.md model/ejemplos/ tests/test_modelo.py
git commit -m "add/funcion_predecir_ejemplos_y_tests"

git push -u origin feature/modelo          # subir la rama a GitHub
```

| Commit | Hora | Archivos |
|---|---|---|
| `1478564` add/modelo_uptime_guard_y_configuracion | 15:27 | `final_model.pkl` (9,2 MB), `config_modelo.json`, `valores_tipicos.json` (+59 líneas) |
| `854d7ad` add/funcion_predecir_ejemplos_y_tests | 15:27 | `predecir.py`, `__init__.py`, `README.md` del modelo, 3 ejemplos JSON, `test_modelo.py` (+362 líneas) |

Después abrió en GitHub el **PR #1 "Modelo Uptime Guard listo para la API"** (`feature/modelo` → `main`), que se fusionó a las 15:30 (`e46fec7`).

> El archivo `final_model.pkl` pesa 9,2 MB. GitHub admite archivos de hasta 100 MB sin Git LFS, así que se pudo subir normalmente. Es imprescindible que esté en el repositorio, porque Render lo necesita para arrancar la API.

> **Evidencia:** [PR #1 → Files changed](https://github.com/jaimeMatea/Productivizacion/pull/1/files).

### 5.3 Miércoles 2/12 · Jaime ajusta el formato (`89f9e6b`, directo a `main`)

Jaime hizo un commit pequeño directamente en `main` para ajustar el formato de `predecir.py` y `test_modelo.py`: quitar líneas en blanco y juntar en una línea un mensaje de error. No cambia el comportamiento.

### 5.4 Miércoles 2/12 - jueves 3/12 · Patricio crea la API desde un fork (PR #2)

Patricio trabajó con un **fork**, una copia del repositorio en su propia cuenta de GitHub (`Patricio-M-Artaza/Productivizacion`). El PR se abre desde la rama del fork hacia el `main` del repositorio original. Es la forma habitual de contribuir a proyectos en los que no se tiene permiso de escritura, y funciona igual aunque se tenga.

```bash
# 1. En GitHub: botón "Fork" en jaimeMatea/Productivizacion → se crea Patricio-M-Artaza/Productivizacion

# 2. Clonar SU fork y enlazar el repositorio original como "upstream"
git clone https://github.com/Patricio-M-Artaza/Productivizacion.git
cd Productivizacion
git remote add upstream https://github.com/jaimeMatea/Productivizacion.git
git fetch upstream
git checkout -b feature/api-flask upstream/main

# 3. Trabajo en tres commits
git add app.py .gitignore
git commit -m "Agrego API Flask con rutas /health y /predict"
git add app.py
git commit -m "Agrego comentarios a app.py"
pip freeze > requirements.txt
git add requirements.txt
git commit -m "Agrego requirements.txt"

# 4. Subir la rama a SU fork ("origin" es el fork)
git push -u origin feature/api-flask
```

| Commit | Fecha | Qué hace |
|---|---|---|
| `0bc01ca` | 02/12 20:36 | `app.py` con `/health` y `/predict/<fabricante>/<int:reasignados>/<int:pendientes>`; `.gitignore` inicial |
| `039ad68` | 02/12 20:49 | Comentarios explicativos en `app.py` |
| `5f5a9a2` | 03/12 15:18 | `requirements.txt` generado con `pip freeze` desde el entorno virtual |

En GitHub apareció el aviso *"feature/api-flask had recent pushes — Compare & pull request"*. Desde ahí abrió el **PR #2 "Agrega API Flask con /health y /predict por path"** con origen `Patricio-M-Artaza:feature/api-flask` y destino `jaimeMatea:main`. Se fusionó el 03/12 a las 15:34 (`c5068bc`).

Como `main` había avanzado mientras tanto (el commit `89f9e6b` de Jaime), el *merge commit* une las dos líneas. No hubo conflictos porque se habían tocado archivos distintos.

> **Evidencia:** [PR #2](https://github.com/jaimeMatea/Productivizacion/pull/2): la cabecera `Patricio-M-Artaza:feature/api-flask → jaimeMatea:main` muestra que viene de un fork.

### 5.5 Jueves 3/12 · Rutas por query y POST (`b6e49da`, directo a `main`)

Jaime añadió directamente en `main` las dos rutas que faltaban para cumplir los requisitos: `GET /predict` con *query parameters* (`request.args.get`) y `POST /predict` con JSON en el cuerpo (`request.get_json`). También declaró `methods=["GET"]` en las rutas existentes.

### 5.6 Jueves 3/12 - viernes 4/12 · Sheila valida la coherencia de los datos (`fix/validar-coherencia` → PR #3)

Al probar la API, Sheila vio que aceptaba discos imposibles, por ejemplo 900 sectores reasignados nuevos en 7 días con 0 sectores reasignados en total. Lo corrigió en una rama `fix/` creada desde el `main` de ese momento (`b6e49da`):

```bash
git checkout main
git pull
git checkout -b fix/validar-coherencia
# ... cambios en model/predecir.py, model/README.md y tests/test_modelo.py ...
python -m pytest
git add model/predecir.py model/README.md tests/test_modelo.py
git commit -m "fix/validar_coherencia_de_los_datos_del_disco"
git push -u origin fix/validar-coherencia
```

El commit `87f7458` (03/12 22:03) añade la función `comprobar_coherencia()` (+38 líneas) y sus tests: 4 casos de discos imposibles y 1 de relleno coherente.

Abrió el **PR #3 "La API rechaza discos con datos imposibles"**. **Lo revisó y fusionó Jaime**, el 04/12 a las 11:55 (`21670b3`).

> **Evidencia:** [PR #3](https://github.com/jaimeMatea/Productivizacion/pull/3): conversación y fusión.

### 5.7 Viernes 4/12 · `CODEOWNERS` (`287e3a6`, desde la web)

Jaime crea `.github/CODEOWNERS` desde la web de GitHub (apartado 3.5).

### 5.8 Domingo 6/12 · Jaime mejora errores y tests (`branch_jaime` → PR #4 y PR #5)

Jaime creó su rama personal desde `main`:

```bash
git checkout main
git pull
git checkout -b branch_jaime
```

**Commit `728f966` "updates" (20:09)**, 6 archivos, +165 / −13 líneas:

- `app.py`: el `POST /predict` comprueba que la petición es JSON (`request.is_json`) y que se puede leer (`get_json(silent=True)`), y devuelve 400 con un mensaje claro en vez de fallar.
- `model/predecir.py`: rechaza valores no finitos (`NaN`, `inf`) y comprueba que los umbrales del semáforo son válidos.
- `tests/test_app.py` (nuevo, 107 líneas): 8 pruebas de la API con el cliente de pruebas de Flask.
- `tests/test_modelo.py`: pruebas de valores no finitos y del semáforo.

```bash
python -m pytest
git add .
git commit -m "updates"
git push -u origin branch_jaime
```

Con este commit abrió el **PR #4**, fusionado a las 22:17 (`b455547`).

**Commit `e0843af` "update" (22:58):** amplía el `.gitignore` (caché de pytest, `.vscode/`, `.env`, archivos del sistema) y hace un ajuste de formato en `test_modelo.py`. Jaime lo hizo **en la misma rama `branch_jaime`**, que ya estaba fusionada:

```bash
git add .gitignore tests/test_modelo.py
git commit -m "update"
git push
```

GitHub permite abrir un nuevo PR desde una rama ya fusionada: compara la rama con `main` y solo muestra los commits que `main` todavía no tiene (aquí, solo `e0843af`). Así se abrió el **PR #5 "gitignore updated"**, fusionado a las 23:01 (`9ced108`).

### 5.9 Lunes 7/12 · Jaime añade el frontend en Streamlit (`branch_jaime` → PR #6)

Jaime volvió a usar su rama `branch_jaime` para añadir una interfaz web en Streamlit que llama a la API:

```bash
git checkout branch_jaime
git add frontend/app_streamlit.py frontend/requirements.txt
git commit -m "update"
git push
```

**Commit `15d025f` "update" (17:13)**, 2 archivos nuevos, +930 líneas:

- `frontend/app_streamlit.py`: formulario para introducir los datos de un disco, llamada a `GET /health` y `POST /predict`, y gráficos del riesgo. La URL de la API se lee de la variable de entorno `API_URL` (por defecto `http://127.0.0.1:5000`).
- `frontend/requirements.txt`: dependencias propias del frontend (streamlit, requests, pandas, numpy, plotly), separadas de las de la API para que Render no las instale.

Abrió el **PR #6 "streamlit frontend created"**, fusionado a las 17:14 (`43fcd9f`). El mismo commit está también en la rama `feature/new_validations_test-app_streamlit`. Es el estado de `main` sobre el que se despliega por primera vez en Render.

### 5.10 Lunes 7/12 · Alejandra: despliegue y documentación (`feature/despliegue-docs` → PR #7)

**Primero, el despliegue.** Alejandra creó el servicio en su cuenta de Render a partir de la rama `main` del repositorio público (`43fcd9f`), con la configuración del apartado 12 de la [guía](GUIA_PASO_A_PASO.md#12-desplegar-en-render). Así la URL pública funcionaba ya con la API de `main`.

**Después, las mejoras y la documentación**, en una rama creada desde `43fcd9f`, con estos cambios:

| Archivo | Cambio |
|---|---|
| `app.py` | Ruta `/` con la descripción de la API; `/health` con `"status": "ok"`; la query acepta las 17 variables (antes los nombres del modelo se **ignoraban sin avisar**); POST con lotes `{"discos": [...]}`; errores 404/405/500 en JSON |
| `model/predecir.py` | En un lote, el error dice qué disco falla (`Disco 1: ...`) |
| `tests/test_app.py` | 11 pruebas nuevas (40 en total) |
| `.python-version`, `render.yaml` | Configuración de Render: Python 3.14, gunicorn, health check |
| `requirements.txt` | Salto de línea final (el archivo no lo tenía) |
| `scripts/probar_api.py` | Prueba todas las rutas contra la URL local o la de Render |
| `README.md`, `docs/` | Guía paso a paso, ejemplos, documentación técnica y este documento |

Pasos, organizados en **commits pequeños, uno por tema**, para que el PR se pueda revisar con facilidad:

```bash
git checkout main
git pull
git checkout -b feature/despliegue-docs

# Aplicar los cambios (feature-despliegue-docs.patch) sin hacer commit todavía
git apply --check feature-despliegue-docs.patch     # comprueba que se aplica limpio
git apply feature-despliegue-docs.patch
# (Alternativa, p. ej. en Windows si git apply se queja de los finales de línea:
#  copiar encima del repositorio los archivos de la carpeta archivos/ del .zip)
git status                                          # 8 archivos modificados/nuevos + docs/ y scripts/
python -m pytest                                    # 40 passed

# Commit 1: código de la API
git add app.py model/predecir.py tests/test_app.py
git commit -m "Errores en JSON, ruta /, query con todas las variables y lotes por POST"

# Commit 2: despliegue
git add .python-version render.yaml requirements.txt
git commit -m "Configuración de despliegue en Render (Python 3.14, gunicorn, health check)"

# Commit 3: script de pruebas
git add scripts/probar_api.py
git commit -m "Script para probar todas las rutas en local o en Render"

# Commit 4: documentación
git add README.md docs/
git commit -m "Documentación: guía paso a paso, ejemplos, doc técnica y trabajo con Git"

git log --oneline -5                                # comprobar los 4 commits
git push -u origin feature/despliegue-docs
```

Después, en GitHub: **Compare & pull request** → título *"Despliegue en Render y documentación"*. En la descripción, la lista de cambios de la tabla anterior. Como hay `CODEOWNERS`, GitHub asigna a @jaimeMatea como revisor. Él lo revisa en *Files changed*, comenta o aprueba (*Review changes → Approve*), y se fusiona con **Merge pull request**. Una vez fusionado, Alejandra publica la versión nueva en Render con **Manual Deploy → Deploy latest commit** (apartado 9).

> **Evidencia:** [PR #7 → Commits](https://github.com/jaimeMatea/Productivizacion/pull/7/commits) y revisor asignado por CODEOWNERS.

## 6. Pull requests

| PR | Título | Autor | Origen → destino | Commits | Fusionado por | Fecha de fusión |
|---|---|---|---|---|---|---|
| #1 | Modelo Uptime Guard listo para la API | Sheila | `feature/modelo` → `main` | 2 | Sheila | 02/12 15:30 |
| #2 | Agrega API Flask con /health y /predict por path | Patricio | `Patricio-M-Artaza:feature/api-flask` → `main` (fork) | 3 | Patricio | 03/12 15:34 |
| #3 | La API rechaza discos con datos imposibles | Sheila | `fix/validar-coherencia` → `main` | 1 | **Jaime** | 04/12 11:55 |
| #4 | updates | Jaime | `branch_jaime` → `main` | 1 | Jaime | 06/12 22:17 |
| #5 | gitignore updated | Jaime | `branch_jaime` → `main` | 1 | Jaime | 06/12 23:01 |
| #6 | streamlit frontend created | Jaime | `branch_jaime` → `main` | 1 | Jaime | 07/12 17:14 |
| #7 | Despliegue en Render y documentación | Alejandra | `feature/despliegue-docs` → `main` | 4 | *(pendiente de revisión)* | |

Todos se integraron con **merge commit**: GitHub crea un commit `Merge pull request #N from ...` con dos padres, el último commit de `main` y el último de la rama. Así el historial conserva qué commits llegaron en cada PR.

> **Evidencia:** [Pull requests → Closed](https://github.com/jaimeMatea/Productivizacion/pulls?q=is%3Apr+is%3Aclosed) con los PR fusionados.

### Ciclo de vida de un pull request

1. **Abrir:** al subir una rama, GitHub muestra *Compare & pull request*. Se elige la rama base (`main`) y la rama a comparar, y se escriben un título y una descripción (qué cambia y cómo probarlo).
2. **Revisar:** en *Files changed* se ven las diferencias línea a línea. Se pueden dejar comentarios en una línea concreta y, al terminar, *Review changes* → *Comment*, *Approve* o *Request changes*.
3. **Corregir:** si hay cambios pedidos, el autor hace nuevos commits en la misma rama y los sube con `git push`; el PR se actualiza solo.
4. **Fusionar:** *Merge pull request* → *Confirm merge*. GitHub ofrece borrar la rama (*Delete branch*).
5. **Actualizar los clones locales:** cada integrante ejecuta `git checkout main && git pull`.

## 7. Registro completo de commits

| # | Hash | Fecha | Autor | Rama | Mensaje | Archivos |
|---|---|---|---|---|---|---|
| 1 | `a238194` | 01/12 16:59 | jaimeMatea | main (web) | Initial commit | README.md |
| 2 | `fb5b488` | 01/12 17:00 | jaimeMatea | main (web) | Update README.md | README.md |
| 3 | `1478564` | 02/12 15:27 | Sheilalbgar | feature/modelo | add/modelo_uptime_guard_y_configuracion | final_model.pkl, config_modelo.json, valores_tipicos.json |
| 4 | `854d7ad` | 02/12 15:27 | Sheilalbgar | feature/modelo | add/funcion_predecir_ejemplos_y_tests | predecir.py, ejemplos, test_modelo.py, README del modelo |
| 5 | `e46fec7` | 02/12 15:30 | Sheila Albarrán García | main | Merge pull request #1 | – |
| 6 | `89f9e6b` | 02/12 18:32 | jaimeMatea | main | update | predecir.py, test_modelo.py |
| 7 | `0bc01ca` | 02/12 20:36 | PMA | feature/api-flask (fork) | Agrego API Flask con rutas /health y /predict | app.py, .gitignore |
| 8 | `039ad68` | 02/12 20:49 | PMA | feature/api-flask (fork) | Agrego comentarios a app.py | app.py |
| 9 | `5f5a9a2` | 03/12 15:18 | PMA | feature/api-flask (fork) | Agrego requirements.txt | requirements.txt |
| 10 | `c5068bc` | 03/12 15:34 | PMA | main | Merge pull request #2 | – |
| 11 | `b6e49da` | 03/12 16:12 | jaimeMatea | main | update | app.py |
| 12 | `87f7458` | 03/12 22:03 | Sheilalbgar | fix/validar-coherencia | fix/validar_coherencia_de_los_datos_del_disco | predecir.py, README del modelo, test_modelo.py |
| 13 | `21670b3` | 04/12 11:55 | jaimeMatea | main | Merge pull request #3 | – |
| 14 | `287e3a6` | 04/12 13:12 | jaimeMatea | main (web) | Add CODEOWNERS file with jaimeMatea as owner | .github/CODEOWNERS |
| 15 | `728f966` | 06/12 20:09 | jaimeMatea | branch_jaime | updates | app.py, predecir.py, test_app.py, test_modelo.py, requirements.txt, CODEOWNERS |
| 16 | `b455547` | 06/12 22:17 | jaimeMatea | main | Merge pull request #4 | – |
| 17 | `e0843af` | 06/12 22:58 | jaimeMatea | branch_jaime | update | .gitignore, test_modelo.py |
| 18 | `9ced108` | 06/12 23:01 | jaimeMatea | main | Merge pull request #5 | – |
| 19 | `15d025f` | 07/12 17:13 | jaimeMatea | branch_jaime | update | frontend/app_streamlit.py, frontend/requirements.txt |
| 20 | `43fcd9f` | 07/12 17:14 | jaimeMatea | main | Merge pull request #6 | – |

Para obtener esta información desde la terminal:

```bash
git log --all --graph --oneline                         # grafo
git log --format="%h %ad %an %s" --date=short           # hash, fecha, autor y mensaje
git show --stat 87f7458                                 # archivos que cambió un commit
git shortlog -sn --all                                  # número de commits por autor
```

## 8. Cómo se hace cada cosa: comandos y pantallas

### Mantener la rama al día con `main`

Si `main` avanza mientras trabajamos en una rama:

```bash
git checkout main
git pull
git checkout mi-rama
git merge main            # traer a mi rama lo nuevo de main
python -m pytest          # comprobar que todo sigue funcionando
git push
```

### Resolver un conflicto

Si dos personas cambian las mismas líneas, `git merge` se detiene y marca el conflicto en el archivo:

```
<<<<<<< HEAD
lo que hay en mi rama
=======
lo que viene de main
>>>>>>> main
```

1. Editar el archivo y dejar la versión correcta, borrando las marcas `<<<<<<<`, `=======` y `>>>>>>>`.
2. `git add <archivo>`
3. `git commit` (Git propone el mensaje del merge)
4. `python -m pytest` y `git push`

En este proyecto no hubo conflictos: cada PR tocó archivos o partes distintas. Ayudó repartir el trabajo por carpetas: Sheila en `model/`, Patricio y Jaime en `app.py`, y Alejandra en el despliegue y `docs/`.

### Mantener un fork sincronizado (caso de Patricio)

```bash
git fetch upstream
git checkout main
git merge upstream/main
git push origin main
```

También se puede hacer desde la web del fork con el botón **Sync fork**.

## 9. Integración con Render

El servicio está en la cuenta de Render de Alejandra y lee la rama `main` del repositorio **público** (opción *Public Git Repository*). Como Render no tiene una conexión de GitHub con el repositorio de Jaime, no recibe avisos de los push y cada versión nueva se publica a mano:

```
rama de trabajo ──PR──► main ──(Manual Deploy → Deploy latest commit)──► Render: build + deploy ──► URL pública
```

- **Lo que hay en `main` es lo que se publica.** Por eso `main` tiene que estar siempre estable y los tests se ejecutan antes de abrir el PR.
- En Render, en **Events**, cada despliegue muestra el commit de `main` que se ha publicado (hash y mensaje). Así se puede saber qué versión del código está en la URL pública.
- Si el servicio lo creara el propietario del repositorio conectando su GitHub (o con el Blueprint de `render.yaml`, que tiene `autoDeployTrigger: commit`), cada merge en `main` se desplegaría solo.

> **Evidencia:** la API desplegada responde en <https://uptime-guard-api.onrender.com/health> (el historial de despliegues, Render → Events, solo lo ve la cuenta del servicio).

## 10. Qué mejoraríamos

Revisando el historial, hay cosas que haríamos de otra forma en un proyecto real:

1. **Mensajes de commit descriptivos.** Mensajes como `update` o `updates` no dicen qué cambia. Mejor en imperativo y concreto: *"Valida que el POST recibe JSON"*, *"Amplía .gitignore con caché de pytest y .env"*.
2. **Nada directo a `main`.** Tres commits entraron en `main` sin pull request (`89f9e6b`, `b6e49da` y `287e3a6`). Se puede impedir con una **regla de protección de rama**: *Settings → Branches → Add branch ruleset* (o *Add rule*) para `main`, con *Require a pull request before merging*, *Require approvals: 1* y *Require review from Code Owners*.
3. **Revisión por otra persona.** En cinco de los seis PR fusionados, quien abrió el PR también lo fusionó. Con la regla anterior, cada PR necesitaría la aprobación de otro integrante.
4. **Una rama por tarea.** Reutilizar `branch_jaime` para tres PR funciona, pero con ramas con nombre de tarea (`fix/post-json`, `chore/gitignore`) el historial se entiende mejor.
5. **Tests automáticos en cada PR.** Un *workflow* de GitHub Actions que ejecute `pytest` en cada pull request y bloquee la fusión si algo falla.

## 11. Chuleta de comandos

| Comando | Para qué |
|---|---|
| `git clone <url>` | Descargar un repositorio |
| `git status` | Ver en qué rama estamos y qué archivos han cambiado |
| `git checkout main` / `git switch main` | Cambiar a la rama `main` |
| `git pull` | Traer los cambios de GitHub a la rama actual |
| `git checkout -b <rama>` / `git switch -c <rama>` | Crear una rama y cambiarse a ella |
| `git add <archivos>` | Preparar archivos para el commit (*staging*) |
| `git commit -m "mensaje"` | Guardar los cambios preparados con un mensaje |
| `git push -u origin <rama>` | Subir una rama nueva a GitHub (después basta con `git push`) |
| `git merge main` | Traer a la rama actual los cambios de `main` |
| `git log --oneline --graph --all` | Ver el historial como grafo |
| `git diff` | Ver los cambios que todavía no están en un commit |
| `git remote add upstream <url>` | Enlazar el repositorio original desde un fork |
| `git apply <archivo.patch>` | Aplicar un parche de cambios |
| `git branch -d <rama>` | Borrar una rama local ya fusionada |
