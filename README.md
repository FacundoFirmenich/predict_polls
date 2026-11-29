# Predict Pulse · Prospectiva electoral

**Una lectura provincial de los escaños, las mayorías posibles y las circunscripciones decisivas.**

IANG — Instituto Argentino para una Nueva Geopolítica · CEDESUR — Centro de Estudios del Sur  
Dirección: Facundo Firmenich

[English](README.en.md) · [Metodología](docs/METODOLOGIA.md) · [Datos y reproducción](docs/REPRODUCIBILIDAD.md) · [Fuentes](docs/FUENTES.md)

## Informes del 29N

| Edición | PDF | PowerPoint editable |
|---|---|---|
| Síntesis · 6 páginas | [Prospectiva electoral 29N corto](reports/Prospectiva%20electoral%2029N%20corto.pdf) | [PPTX corto](reports/Prospectiva%20electoral%2029N%20corto.pptx) |
| Informe completo · 19 páginas | [Prospectiva electoral 29N full](reports/Prospectiva%20electoral%2029N%20full.pdf) | [PPTX completo](reports/Prospectiva%20electoral%2029N%20full.pptx) |

La edición corresponde al ejercicio prospectivo fechado para el **29 de noviembre de 2026**. Los ficheros conservan el corte informativo y la especificación seleccionada; no se actualizan con el escrutinio posterior.

## Cuatro lecturas, una comparación comprensible

| Método | Qué incorpora | Derechas: PP + UPN + Vox | Resto, sin Junts ni CC | Junts | CC |
|---|---|---:|---:|---:|---:|
| **Atlas** | Modelo propio a partir de datos crudos del CIS; sin incorporar el último debate | **177 ±3 · 174–180** | 163 ±3 | 8 | 2 |
| **Pulso** | Atlas más lectura socioelectoral propia ponderada de la tendencia disponible y del último debate a cuatro | **172 ±3 · 169–175** | 168 ±3 | 8 | 2 |
| **Tupla CIS–GAD3** | Contraste CIS–GAD3, con la misma ponderación cualitativa seleccionada | **174 ±3 · 171–177** | 165 ±3 | 9 | 2 |
| **Tupla CIS–40dB** | Contraste CIS–40dB, con la misma ponderación cualitativa seleccionada | **183 ±3 · 180–186** | 157 ±3 | 8 | 2 |

Los tres resultados principales son **Pulso y las dos tuplas separadas**. Atlas permite ver qué cambia al incorporar la última capa. **176 escaños** es la referencia de mayoría absoluta del Congreso. Junts y Coalición Canaria se muestran por separado: su eventual apoyo a una investidura es una condición política, no una asignación automática a ninguno de los otros grupos. «Resto» es una agrupación contable; no presupone una coalición unitaria.

La banda **±3 escaños** es una banda de escenarios de presentación, de seis escaños de amplitud total. **No tiene cobertura probabilística calibrada**. Los extremos de partidos o grupos no deben sumarse entre sí.

## Dónde puede decidirse un escaño

Los informes incluyen mapas de las **circunscripciones**, hemiciclos de 350 escaños con la referencia de 176 y resultados provinciales. El mapa utiliza una escala aproximada: **menos de 1.000**, **1.000–menos de 5.000**, **5.000–menos de 10.000** y **10.000 o más votos equivalentes**. El detalle relativo se conserva en puntos porcentuales.

Se calcula cuánta transferencia entre dos candidaturas de grupos diferentes haría cambiar el reparto provincial bajo el escenario. Es una medida de sensibilidad del modelo, no un recuento observado de votos pendientes ni una medición exacta del margen real.

## Nuestra metodología

1. **Atlas:** perfiles de entrevistas reales del CIS, ponderación de la fuente, predicción mediante LLM y traducción a las candidaturas legales de cada provincia. La geografía y los atributos socioelectorales son parte del método.
2. **Tuplas de contraste:** CIS–GAD3 y CIS–40dB mantienen identidades y pesos propios. GAD3 corresponde al estudio encargado por **ABC**; 40dB, al de **EL PAÍS y Cadena SER**. Identificar esos encargantes no atribuye intenciones ni demuestra sesgo.
3. **Lectura socioelectoral propia ponderada:** Pulso incorpora tendencia y último debate mediante una regla explícita de transferencia; esa misma especificación se reproduce sobre cada tupla. Las hipótesis cualitativas se distinguen de los efectos causales medidos.

El método integra esos componentes en una aplicación propia al CIS y al reparto provincial español. Su relación con Matching-LLM es un **antecedente metodológico**, no una afirmación de réplica exacta ni de superioridad predictiva demostrada. [Explicación completa y ponderaciones](docs/METODOLOGIA.md).

## Acceso a los datos y al código

[Resultados nacionales y provinciales](data/reproduced/) · [Umbrales provinciales](data/provincial_frontiers.csv) · [Entradas congeladas](data/frozen_payload.json) · [Verificación](data/reproduced/verification.json)

```bash
python -m pip install -r requirements.txt
python reproduce.py
```

El comando reproduce los resultados desde las matrices provinciales congeladas, contrasta los nueve escenarios de participación de cada variante y verifica los repartos con algoritmos independientes y aritmética racional. No requiere API, GPU, credenciales ni nuevas llamadas a un LLM. [Alcance exacto de la reproducción](docs/REPRODUCIBILIDAD.md).

Los materiales de terceros mantienen sus condiciones de uso y atribución. La disponibilidad pública del repositorio no modifica las obligaciones aplicables a la difusión de información electoral. [Fuentes y referencia normativa](docs/FUENTES.md).
