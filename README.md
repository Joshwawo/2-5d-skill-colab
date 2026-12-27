# 2-5d-skill-colab

Base endurecida de **2-5d-skill** para crear Shorts verticales animados en 2.5D (`1080x1920`, personajes 2D dibujados en código sobre escenarios 3D renderizados con Blender Cycles, sin generadores de video con IA), lista para clonar y ejecutar en **Google Colab (GPU L4 / T4)** sin perder tiempo en configuración.

> **Créditos y licencia:** Este repositorio está construido sobre **Historias em codigo** de [paullabs/historias-em-codigo](https://github.com/paullabs/historias-em-codigo) (ver [`LICENSE`](LICENSE)).

---

## Qué problemas resuelve esta versión

Respecto al flujo base, este repositorio ya trae integradas 5 mejoras probadas en local y en Google Colab:

1. **GPU garantizada sin caídas silenciosas (`--gpu`):** `scripts/short.py` reenvía `LD_LIBRARY_PATH` a Blender y, si pides `--gpu` pero Blender no detecta una tarjeta (`OPTIX`, `CUDA`, `HIP` o `ONEAPI`), se detiene de inmediato con un error claro en lugar de renderizar silenciosamente en CPU (~9 veces más lento).
2. **Setup de Colab en un solo paso (`colab/setup.sh`):** registra `/usr/lib64-nvidia` con `ldconfig`, instala las librerías gráficas y las fuentes del sistema necesarias para los textos 2D (`fontconfig`, `fonts-dejavu-core`, `fonts-liberation`), descarga **Blender 5.2.6** verificando su SHA-256 oficial e instala el motor fijado y los 36 paquetes bloqueados usando `uv` (mucho más rápido que `pip` y compatible con Colab sin `python3-venv`).
3. **Validador de transiciones (`EMENDAS`) antes de renderizar:** revisa `plano.py` antes de lanzar `proof`, `draft` o `final` para comprobar que las escenas existan y que cada objeto de transición coincida con su orientación horizontal o vertical. Evita descubrir un fallo tras terminar todo el render 3D.
4. **Más núcleos CPU para el armado 2D y unión (`--workers`):** quita los topes rígidos anteriores (4 y 6 procesos) y aprovecha los núcleos disponibles de la máquina automáticamente para `compoe.py` y hasta 12 procesos en `monta.py` (también configurable con `--workers N`).
5. **Calidad de Cycles configurable (`--samples`):** permite ajustar las muestras de luz en Blender (por defecto `8` en `final` y `4` en `draft`).

---

## Estructura del repositorio

| Ruta | Qué contiene |
| :--- | :--- |
| `scripts/short.py` | CLI principal para comprobar el entorno, instalar el motor, preparar voz, pruebas, render borrador/final, hojas de contacto, QA y PNGs de personajes. |
| `scripts/requirements.lock` | Dependencias Python con versiones exactas y hashes SHA-256 (`--require-hashes --only-binary=:all:`). |
| `scripts/model_locks.json` | Revisiones y hashes SHA-256 fijados para los modelos de alineación de voz (Whisper). |
| `colab/setup.sh` | Script automatizado para dejar listo un entorno de Google Colab en ~1 minuto. |
| `colab/render.ipynb` | Notebook listo para clonar este repo, preparar Colab y renderizar un proyecto desde Google Drive. |
| `references/` | Guías de dirección (`directing.md`), referencia del motor (`engine.md`) y modelo de seguridad (`security.md`). |
| `SKILL.md` | Flujo de trabajo completo para crear un Short de principio a fin. |
| `.gitignore` | Bloquea `.env`, llaves, archivos multimedia pesados y carpetas de proyectos (`shorts/`, `_draft/`, `_final/`, `_prova/`). |

---

## Uso rápido en Google Colab (recomendado para render final)

El flujo ideal es preparar el guion, la voz, las escenas y los stills (`proof`) en tu computadora o servidor, y usar Colab únicamente para el render final en GPU.

### 1. Empaqueta tu proyecto limpio

Comprime la carpeta de tu proyecto **excluyendo** carpetas temporales (`_draft/`, `_final/`, `_prova/`, `__pycache__/`):

```bash
cd ~/shorts
zip -r mi-short.zip mi-short -x "mi-short/_draft/*" "mi-short/_final/*" "mi-short/_prova/*" "*/__pycache__/*"
```

*(La voz y la mezcla `som/mix.wav` ya van dentro del ZIP; no hace falta poner ninguna API key en Colab.)*

### 2. Opción A: Usando el notebook `colab/render.ipynb`

1. Sube `mi-short.zip` a Google Drive dentro de `Mi unidad/2-5d-skill-colab/`.
2. Abre [`colab/render.ipynb`](colab/render.ipynb) en Google Colab.
3. Ve a **Entorno de ejecución → Cambiar tipo de entorno de ejecución → GPU → L4** (o **T4** si L4 no tiene capacidad temporalmente).
4. En la celda 1 cambia `PROJECT = "mi-short"` y `PROOF_SPEC = "A:70"` (una escena y frame válidos de tu `plano.py`).
5. Ejecuta las celdas en orden:
   - Clona este repo y corre `colab/setup.sh` (guarda el tarball de Blender en Drive como caché para futuras sesiones).
   - Corre una prueba rápida de 1 frame en GPU (`proof --gpu`) que valida `EMENDAS`, GPU y fuentes 2D.
   - Ejecuta el render final reanudable (`final --gpu`), corre `qa`, genera `sheet-final.jpg` y copia el `.mp4` final a `Mi unidad/2-5d-skill-colab/results/`.
6. **Cierra/desconecta el entorno de ejecución** al terminar para no seguir consumiendo unidades de cómputo.

### 3. Opción B: Desde terminal / script en Colab

```bash
git clone --depth 1 https://github.com/Joshwawo/2-5d-skill-colab.git /content/2-5d-skill-colab
bash /content/2-5d-skill-colab/colab/setup.sh

export BLENDER=/content/blender-5.2.6-linux-x64/blender
export SHORTS_HOME=/content/2-5d-skill-home
export LD_LIBRARY_PATH="/usr/lib64-nvidia${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"
unset DISPLAY

PY="$SHORTS_HOME/venv/bin/python"
S="/content/2-5d-skill-colab/scripts/short.py"

# 1) Validar transiciones, GPU y fuentes en 1 frame
"$PY" "$S" proof /content/work/mi-short A:70 --gpu

# 2) Render final reanudable (usa --lanes 2 en L4 con >=30 GB RAM, o --lanes 1 en T4)
"$PY" "$S" final /content/work/mi-short --gpu --lanes 2

# 3) Control de calidad y hoja de contacto
"$PY" "$S" qa /content/work/mi-short
"$PY" "$S" sheet /content/work/mi-short
```

---

## Uso local (preparación de proyectos)

### Instalación inicial

Requisitos: **Python 3.10+**, **Blender 5+** y **FFmpeg**.

```bash
git clone https://github.com/Joshwawo/2-5d-skill-colab.git
cd 2-5d-skill-colab
python3 scripts/short.py check
python3 scripts/short.py setup --install
```

Usa el Python del entorno virtual que imprime `setup --install` (por defecto `~/.2-5d-skill/venv/bin/python`) para todos los comandos siguientes.

### Referencia de comandos (`short.py`)

| Comando | Qué hace |
| :--- | :--- |
| `check` | Verifica Python, Blender, FFmpeg, motor fijado, paquetes y espacio en disco. |
| `setup [--install]` | Descarga y verifica por SHA-256 el motor de `paullabs` y aplica los parches; `--install` crea el venv desde `requirements.lock`. |
| `new PROYECTO [--from simples\|emus\|otis]` | Crea un proyecto nuevo a partir de una plantilla. |
| `voice PROYECTO AUDIO [--lang es\|en]` | Limpia la voz y calcula el frame exacto de cada palabra y subtítulo. |
| `proof PROYECTO A:20,60 B:150 [--gpu]` | Valida `EMENDAS` y genera una hoja de stills (`prova.jpg`) para revisar encuadres y luces. |
| `sound PROYECTO` | Mezcla música y efectos bajo la voz (`som/mix.wav`). |
| `draft PROYECTO [--gpu] [--samples N]` | Render rápido de borrador (1 de cada 3 frames, escenarios al 30%, con audio). |
| `final PROYECTO [--gpu] [--lanes N] [--workers N] [--samples N] [--redo A,B]` | Render final `1080x1920` reanudable (conserva los frames terminados si se interrumpe). |
| `sheet PROYECTO [--from final\|draft]` | Genera la hoja de contacto (`sheet-final.jpg`) con cuadros clave del video. |
| `qa PROYECTO` | Revisa resolución, duración, saltos de frame, audio (`LUFS` y pico) y devuelve `PASS` o avisos. |
| `character PROYECTO NOMBRE [--face F] [--turn DEG] [--out FILE.png]` | Exporta un personaje en PNG transparente. |

### Opciones útiles de render

- `--gpu`: fuerza el uso de tarjeta gráfica en Blender (`OPTIX`/`CUDA`/`HIP`/`ONEAPI`). Si no encuentra GPU, falla al instante en vez de pasar a CPU.
- `--lanes N`: cuántas escenas renderizar en paralelo (por defecto `2`; recomendado `2` en L4 y `1` en T4).
- `--workers N`: procesos de CPU para el armado 2D (`compoe.py`) y la unión final (`monta.py`). Con `0` (por defecto) calcula el número óptimo según los núcleos disponibles.
- `--samples N`: muestras de luz en Cycles (por defecto `8` en `final` y `4` en `draft`).

---

## Transiciones válidas (`EMENDAS` en `plano.py`)

El motor usa activos distintos según la dirección de la transición `(dx, dy)`. `short.py` valida esto automáticamente antes de renderizar:

| Dirección `(dx, dy)` | Orientación | Objetos válidos |
| :--- | :--- | :--- |
| `(1, 0)` o `(-1, 0)` | Horizontal (`_h`) | `barris`, `caixotes`, `coluna`, `cortina`, `poste`, `sacos`, `trelica`, `trigo`, `tronco`, `tronco2` |
| `(0, 1)` o `(0, -1)` | Vertical (`_v`) | `tijolo`, `viga` |
| Cualquiera | Procedural | `portal` (con diccionario de coordenadas `P`) |

---

## Seguridad y buenas prácticas

- **Integridad verificada:** el motor de `paullabs` (commit `684de45f493f`), Blender `5.2.6`, todos los wheels de `requirements.lock` y los modelos de voz en `model_locks.json` se validan por **SHA-256** antes de ejecutarse.
- **Entorno aislado:** los subprocesos solo reciben las variables de la lista `_ENV_ALLOW` en `short.py` (nunca se reenvía todo el entorno del sistema ni tus API keys).
- **Qué NO subir nunca a este repositorio:** archivos `.env`, llaves de API (ElevenLabs, OpenAI, tokens de GitHub), proyectos personales (`shorts/`), voces o videos `.mp4`. Este repo es únicamente la base del motor y sus scripts de Colab.

---

## Problemas frecuentes y tiempos esperados

- **¿Cuánto tarda un Short en GPU L4?** Un Short de ~45 segundos (~1,500 frames en total contando transiciones) toma alrededor de **35 a 45 minutos** en L4 (unos ~30-35 min de Cycles 3D en GPU + ~5-10 min de armado 2D y codificación en CPU). Un Short de ~30 segundos ronda los **20 a 25 minutos**.
- **Error `SHORTS_GPU=1 requested but Blender found no GPU`:** corre `colab/setup.sh` (o registra `/usr/lib64-nvidia` con `ldconfig`) y exporta `LD_LIBRARY_PATH="/usr/lib64-nvidia:$LD_LIBRARY_PATH"` antes de invocar `short.py`.
- **Error `Invalid EMENDAS in plano.py`:** estás usando un objeto de transición con la dirección equivocada (por ejemplo `tijolo` en horizontal). Cámbialo por uno de la tabla de arriba para esa orientación.
- **Error HTTP 503 al pedir GPU L4 en Colab:** es falta temporal de capacidad de L4 en Google Colab; reintenta unos minutos después o usa una **T4** con `--lanes 1`.
