# Metodología · edición 29N

## Qué mide cada resultado

La unidad de adjudicación es la **circunscripción del Congreso**: 50 provincias, Ceuta y Melilla. Se conservan candidaturas legales, magnitudes provinciales y voto en blanco. Se agregan escaños después del reparto, no antes. PP, UPN y Vox se agrupan para la lectura de las derechas; Junts y Coalición Canaria quedan separados de ambos conjuntos principales.

Atlas es nuestro modelo a partir de datos crudos del CIS **sin incorporar el último debate**. Pulso incorpora la lectura socioelectoral propia ponderada. Las tuplas CIS–GAD3 y CIS–40dB se presentan separadamente, con la misma especificación cualitativa aplicada a sus respectivas matrices. No se presenta una tupla conjunta.

## 1. Perfiles reales y geografía provincial: Atlas

La inferencia individual de origen se identifica como F0, emitida el 9 de noviembre de 2026, con **5.024 entrevistas reales del estudio CIS 3582**, cuyo trabajo de campo terminó el 6 de octubre. Se utiliza la ponderación `PESO` de la fuente. Las predicciones se condicionan por comunidad autónoma, sexo, edad agrupada, estudios, situación laboral, tamaño de municipio y provincia. Estudios, empleo y tamaño del municipio aportan la dimensión socioeconómica; no se imputa una renta individual no observada.

El modelo registrado es `gpt-6.1-sol`, con esfuerzo de razonamiento `medium`. Sus salidas son predicciones sobre perfiles observados; **no son entrevistas humanas adicionales**. El origen y las huellas de la emisión se conservan en [profile_inference.json](../provenance/profile_inference.json).

Las actualizaciones agregadas del CIS, incluida la del estudio 3587 con trabajo de campo del 10 al 17 de noviembre, actualizan la señal nacional manteniendo la geografía provincial de origen. Por ello, una actualización agregada no equivale a disponer de nuevas observaciones individuales en cada provincia. El reparto de las candidaturas menores conserva las proporciones locales congeladas en la entrada correspondiente.

El método integra predicción por perfiles, información humana, ponderación y traducción electoral. El antecedente Matching-LLM se reconoce en [Fuentes](FUENTES.md); nuestra adaptación al CIS y a las candidaturas españolas no se presenta como réplica literal del artículo.

## 2. Tuplas de contraste CIS–GAD3 y CIS–40dB

Para los anclajes nacionales de PP, PSOE y Vox, la combinación archivada es:

\[
t_{p,f}=c_p+w_f(s_{p,f}-c_p).
\]

`c` es la estimación publicada del CIS; `s`, la de la encuestadora; `w`, el peso histórico común a esos partidos dentro de cada pareja. Los pesos congelados son aproximadamente **0,626375534489 para GAD3** y **0,882464559085 para 40dB**. Se conservan el código y los paneles históricos de estimación y evaluación en [provenance](../provenance/). Esos objetivos se proyectan sobre la geografía provincial heredada, conservando las candidaturas legales.

GAD3 corresponde al barómetro para **ABC**, con campo del 16 al 19 de noviembre y ficha principal de 1.501 entrevistas. 40dB corresponde al estudio para **EL PAÍS/Cadena SER**, con campo del 10 al 21 de noviembre y 7.500 entrevistas. Son los encargantes de los estudios utilizados; no se establece un ranking de sus mayores clientes por facturación. Las diferencias de modo y periodo de campo siguen siendo relevantes.

Los pesos se obtienen con historia electoral anterior; no se vuelven a estimar con el desenlace del 29N. El contraste temporal de Congreso tiene una única elección evaluable fuera de la historia de ajuste: no sostiene por sí solo una superioridad general.

## 3. Nuestra lectura socioelectoral propia ponderada: Pulso

Pulso introduce dos operaciones explícitas sobre las proporciones provinciales congeladas: transporte de la tendencia disponible y transferencia cualitativa asociada al último debate a cuatro.

### Tendencia

Se usan las **cinco últimas ventanas disponibles de 40dB**, que se solapan. Su dependencia se representa mediante la matriz de muestras compartidas de [TREND_ARCHIVE.json](../data/TREND_ARCHIVE.json). No se tratan como cinco muestras independientes ni como cinco nuevas jornadas observadas después del fin del campo, el 21 de noviembre.

El ajuste GLS de las variaciones absolutas transporta la caída de PP a lo largo del horizonte observado de la especificación seleccionada: **0,4061689146 puntos porcentuales** a escala nacional. Su distribución territorial sigue el peso local de PP+UPN relativo al promedio ponderado por censo residente. La parte transferida a Frente Amplio depende de las pendientes positivas relativas de PSOE y Frente Amplio; donde no existe candidatura legal de Frente Amplio, esa parte va a PSOE. La meseta de Vox en este paso es una hipótesis impuesta.

### Debate: lectura y traducción numérica

La lectura cualitativa incorporada al informe se formula así: **«Según el consenso de las principales consultoras políticas y de los principales medios de información no facciosos»**, el debate perjudica al PP, favorece ligeramente a Vox, favorece al PSOE y favorece con mayor claridad a Frente Amplio y a las izquierdas menores. El encuadre contempla movilización de la izquierda, desempeño de Ada Colau, coherencia de la coalición progresista y dificultades de articulación de un eventual gobierno de derechas.

Esta formulación expresa la síntesis cualitativa adoptada. El cálculo no estima el grado de consenso del conjunto de consultoras y medios ni identifica un efecto causal por partido. La interpretación sobre Podemos y el posible arrastre indirecto a ERC forma parte de la lectura política; el código **no les asigna una prima cuantitativa directa adicional**.

La especificación numérica seleccionada usa una fracción de indecisión `u = 0,10`, afinidad hacia PP de `a = 0,40` y respuesta `r = 0,25`. Para cada circunscripción:

\[
m_j=u\,r\,\min(1,a\,p_j/\bar p),
\]

donde `p_j` es la proporción inicial PP+UPN y `p̄` su promedio ponderado por censo residente. De la masa redirigida, **dos tercios van a Frente Amplio y un tercio a Vox**. Si no existe candidatura legal de Frente Amplio, sus dos tercios permanecen en PP+UPN. El donante conserva la proporción entre sus candidaturas locales.

El PSOE puede beneficiarse del paso de tendencia; **no recibe una transferencia adicional en el paso numérico de debate**. Así se distingue la amplitud de la lectura política de su implementación cuantitativa efectiva. Los coeficientes son magnitudes de escenario elegidas por el análisis, no estimaciones causales ajustadas a observaciones del debate.

La participación del caso seleccionado es **0,77922 para el censo residente** y **0,18 para el exterior**. La composición del voto exterior conserva la matriz provincial inicial, sin prima de debate. Se reasigna preferencia dentro de la masa modelada; no se añaden entrevistas ni votantes.

## Escaños, mayorías y horquillas

La adjudicación provincial emplea D’Hondt, el umbral del 3% sobre voto válido —incluido el blanco en el denominador— y una candidatura ganadora para cada ciudad autónoma. Se verifican las magnitudes y el total de **350 escaños**. El modelo no observa un sorteo electoral; si una aplicación distinta presenta un empate exacto que requiera sorteo, necesita tratarlo expresamente.

Los hemiciclos mantienen la marca de **176** y muestran composición por escenario. Junts y CC no se asignan automáticamente a una coalición. Las sumas condicionadas a su apoyo son hipótesis políticas, no pactos pronosticados.

La presentación usa **±3 escaños**, amplitud total de seis. Esta decisión de comunicación no se confunde con la malla reproducida de nueve combinaciones de participación: residente `{0,75; 0,77922; 0,80}` y exterior `{0,09; 0,18; 0,36}`. Ninguna de las dos tiene cobertura predictiva calibrada. Los errores de fuente, modelo, geografía y participación no quedan resumidos por una probabilidad validada.

## Mapa de circunscripciones críticas

Se busca, entre transferencias bilaterales de candidaturas de grupos diferentes, la primera que modifica el número de escaños de las derechas en cada circunscripción. Se usa bisección numérica y se expresa el umbral como fracción del voto modelado, puntos porcentuales y votos equivalentes bajo la participación seleccionada.

La escala aproximada distingue **<1.000**, **1.000–<5.000**, **5.000–<10.000** y **≥10.000**. Un umbral bajo indica sensibilidad del reparto a esa transferencia concreta. No equivale a saber cuántos votos reales faltan a un partido. Se verifican ambos lados de los 156 umbrales de Pulso y de las dos tuplas mediante adjudicación secuencial y racional. La precisión numérica del umbral no añade precisión empírica a la predicción de voto.

## Qué queda demostrado por esta edición

La reproducción confirma que la especificación congelada produce los resultados publicados: Atlas 177, Pulso 172, CIS–GAD3 174 y CIS–40dB 183 escaños de PP+UPN+Vox en el caso seleccionado. Confirma también la consistencia provincial y la aritmética de las sensibilidades. La exactitud electoral y la cobertura de las bandas requieren evaluación frente a resultados independientes, con el corte y las versiones preservados.
