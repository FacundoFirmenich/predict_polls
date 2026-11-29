# Datos y reproducción

## Ejecución

Python 3.12 o posterior y NumPy 2.x. Desde la raíz del repositorio:

```bash
python -m pip install -r requirements.txt
python reproduce.py
```

Las salidas se crean en `reproduced/`. Para escoger otro destino:

```bash
python reproduce.py --output mi_reproduccion
```

No se utilizan red, API, credenciales ni GPU. No hay aleatoriedad ni semilla. El programa no vuelve a ejecutar la inferencia individual F0: reproduce la **traducción provincial y la ponderación seleccionada desde las matrices congeladas**. La procedencia de F0 se identifica por separado.

## Archivos y significado

| Archivo | Contenido |
|---|---|
| `data/frozen_payload.json` | Candidaturas, censos, magnitudes, matrices Atlas/tuplas y ventanas de tendencia utilizadas |
| `data/TREND_ARCHIVE.json` | Dependencia entre ventanas y coeficientes históricos congelados |
| `data/selected_archive.json` | Vectores seleccionados archivados el 27-XI y referencia Atlas |
| `data/expected_results.json` | Resultados esperados de las tres variantes y fronteras provinciales |
| `data/reproduced/results.json` | Resultados nacionales y provinciales reproducidos de los nueve casos por variante, más Atlas |
| `data/reproduced/provincial_results.csv` | Todas las candidaturas por circunscripción para los cuatro resultados seleccionados |
| `data/provincial_frontiers.csv` | 156 fronteras: Pulso, CIS–GAD3 y CIS–40dB, 52 circunscripciones cada una |
| `data/spain_nuts3.geojson` | Geometría GISCO 2024 para la representación territorial |
| `provenance/` | Procedencia y paneles históricos de las tuplas |
| `reports/` | PDF finales y PowerPoint editables |
| `MANIFEST.sha256` | Integridad de los archivos de esta edición |

`code` identifica circunscripción; `district_seats`, su magnitud; `legal_list`, candidatura; `party_index`, agrupación de la matriz; `vote_pct`, proporción de voto modelado en porcentaje; `seats`, adjudicación entera. El voto en blanco participa del denominador válido y no recibe escaños. Los votos equivalentes del mapa no son recuentos observados.

## Comprobaciones reales

La ejecución comprueba **1.404 vectores provinciales**: tres variantes × nueve combinaciones de participación × 52 circunscripciones. En Pulso, los nueve vectores nacionales y las nueve matrices provinciales coinciden con la emisión seleccionada. En los cuatro casos principales se contrastan **208 adjudicaciones provinciales** con implementación secuencial independiente y aritmética racional. Se verifican **312 lados de frontera**, dos por cada uno de los 156 umbrales provinciales.

Todos los resultados seleccionados suman 350 escaños. La igualdad de proporciones se comprueba con tolerancia absoluta inferior a `1e-11` puntos porcentuales; los escaños se comparan como enteros exactos. Esa tolerancia es computacional, no una estimación de error demoscópico.

El verificador devuelve `PASS` únicamente si coinciden esas condiciones. La comprobación valida la reproducción numérica de esta especificación. No constituye validación predictiva, calibración de las horquillas ni nueva recogida de entrevistas. Los nueve casos de participación y la banda ±3 de presentación son objetos distintos.

## Integridad y versiones

Las fechas originales se conservan dentro de las entradas. La fecha del commit público identifica su publicación técnica; no retrodata la difusión pública de todos los archivos. Los hashes identifican bytes, no demuestran exactitud científica por sí solos. La rama pública no necesita conversaciones, credenciales ni rutas personales para ejecutar el análisis.

Los informes PDF/PPTX se entregan como artefactos finales. El comando reproduce sus cifras y matrices; **no reconstruye automáticamente la composición gráfica de cada diapositiva**.
