# Datos y entrenamiento del modelo

## De dónde salen los datos

- **Fuente:** [Backblaze Drive Stats](https://www.backblaze.com/cloud-storage/resources/hard-drive-test-data). Estado diario (atributos SMART) de unos 340.000 discos de los centros de datos de Backblaze. Backblaze permite usar los datos citándolos como fuente.
- **Archivos originales:** zips trimestrales de Q4 2025 (solo como historial), Q1 2026 (entrenamiento) y Q2 2026 (prueba de abril). Ocupan más de 3 GB y no se suben a GitHub.
- **Periodo de entrenamiento:** 9 fechas semanales del 1 de enero al 26 de febrero de 2026.
- **Muestra:** todos los discos que fallan en los 30 días siguientes y una muestra al azar de discos sanos (semilla 42).
- **Split:** 80 % train / 20 % test por disco (un mismo disco nunca está en los dos), estratificado y con semilla 42.
- **Sin datos personales:** solo números de serie y lecturas técnicas de los discos.

## Archivo exacto con el que se entrenó

| Dato | Valor |
|---|---|
| Archivo | `data/train/train.csv` del repositorio [Sheilalbgar/uptime-guard](https://github.com/Sheilalbgar/uptime-guard) |
| Versión del repositorio | commit `9800b2a` |
| Tamaño | 20.760 filas (2.200 fallos) |
| Huella MD5 | `c78613119e12770e2f63fedd64345421` |

Cómo se llega desde los zips hasta `train.csv`: notebooks `01_Fuentes` y `02_LimpiezaEDA` y script `src/data_processing.py` del repositorio original.

## Cómo volver a entrenar

Desde la raíz del proyecto, con el entorno virtual activado:

1. Clonar [uptime-guard](https://github.com/Sheilalbgar/uptime-guard) en la misma carpeta que este proyecto (o cambiar `RUTA_TRAIN` al principio del script).
2. Ejecutar:

```
python model/entrenar_modelo.py
```

El script crea de nuevo `final_model.pkl`, `config_modelo.json` y `valores_tipicos.json` en esta carpeta:

- Pipeline: mediana para los huecos → log(1 + x) en las variables asimétricas → One-Hot en fabricante y datacenter.
- Random Forest: 300 árboles, `max_depth = 12`, `min_samples_leaf = 5`, `random_state = 42`.
- Umbrales con validación cruzada agrupada por disco: vigilar 0,20 (detecta al menos el 70 % de los fallos) y sustituir 0,55 (al menos el 85 % de alarmas acertadas).

Comprobado: con este archivo y las versiones de `requirements.txt` (Python 3.14, scikit-learn 1.9.1), el modelo nuevo da las mismas predicciones que `final_model.pkl` en test y en abril, y los dos JSON salen idénticos.
