# Control del 3 de diciembre de 2026: evaluación provisional del 29N

La posición predictiva empeora respecto del corte previo: el escrutinio provisional CER contradice la hipótesis central de Pulso. Se conserva la emisión pública del29N del commit 3ba262faaefe7343ef8a458daf8d33f50ae6c2c0; no se ajustan coeficientes después de observar el escrutinio. El169 de una exploración anterior no es la emisión seleccionada de172.

| Emisión seleccionada | PP+UPN+Vox | Banda de presentación | Observado provisional | Error firmado |
|---|---:|---:|---:|---:|
| ATLAS | 177 | 174–180 | 186 | -9 |
| PULSO | 172 | 169–175 | 186 | -14 |
| CIS_GAD3 | 174 | 171–177 | 186 | -12 |
| CIS_40DB | 183 | 180–186 | 186 | -3 |

La comparación principal es por candidatura. En Atlas, PP estaba sobreestimado en0,98pp y15escaños; PSOE en3,51pp y12; Vox infraestimado en4,97pp y24. Pulso reduce el error de voto del PP a−0,28pp, pero aumenta la sobreestimación del PSOE a3,88pp y mantiene Vox en28 frente a52escaños observados. Su corrección sociológica no mejora ese desenlace. La tupla40dB se acerca al total de bloque, pero compensa PP−10escaños con Vox+7. Ninguna proximidad de bloque demuestra precisión por candidatura.

El reparto heredado entre partidos menores también requiere revisión: Podemos propio2,33% frente a0,32%; ERC1,96% frente a3,00%; Adelante Andalucía0,60% frente a1,91% en Atlas. Son discrepancias con el escrutinio, no atribuciones de intención ni pruebas de una causa concreta. Geografía congelada, correcciones individuales antiguas, arrastre nacional agregado y priors cualitativos son componentes a contrastar por separado. Una elección no acredita superioridad general de ningún método.

## Denominadores y límites

RTVE reproduce el escrutinio provisional de Interior: 28.593.848votantes; 303.309nulos; 28.290.539válidos, incluidos359.232blancos. Los48grupos partidarios publicados suman27.931.307votos y350escaños. La participación sobre el censo de35.957.796 mostrado por esa fuente es79,5206%. Ese censo difiere en4.254 del35.953.542 usado por el pronóstico: se conserva la discrepancia. Las predicciones incorporaban CERA18% y el recuento provisional no es el escrutinio general con CERA. La comparación queda provisional. No se declaran resultados definitivos ni cobertura calibrada de±3.

`errors_comparable.csv` conserva72comparaciones:18grupos×4métodos. `published_forecasts.json` mantiene las52categorías de cada método; `outcome_provisional.json` las48de la fuente más el blanco. No se fuerza la identidad de categorías pequeñas no alineadas. Las52circunscripciones observadas y la evaluación completa provincial quedan pendientes de admisión oficial.

## Control CIS y custodia

La revisión consultó36fuentes y completó35descargas; Interior devolvió403. Conservan sus hashes los documentos de datos CIS3587, su informe técnico, MD3584, elCSVGAD3, elPDF40dB y las tablas auditadas de Ateneo. El índice oficial incorporó el3dic el estudio3586, Tendencias socialesVI; su documentación completa todavía no está admitida. No se convierte esa publicación posterior al29N en información disponible antes de votar. La inferencia individual nueva sigue pendiente. Los fallos de acceso no se interpretan como ausencia de publicaciones.

El acceso directo a Interior devolvió403. La antigua rama de investigación devuelve404; el repositorio público actual fue creado el29nov y solo conserva main. La auditoría se añade en una rama separada, sin modificar main, ni los informes ni las matrices congeladas. La fuenteRTVE está enDrive, id1AfUVsRiZmKFUo2XX0dr7jd_yHVkMB4gl; elSHA256 del proveedor coincide con la descarga. No se ha verificado una segunda lectura completa remota ni la custodiaDrive del conjunto de esta auditoría.

El disco local devolvió Errno28 y ERROR112. El recibo local que se intentó guardar quedó vacío y no es evidencia válida. Se detuvieron las escrituras locales. Este cálculo y estos archivos se construyeron en memoria para su custodiaGit. No se borraron fuentes,PDF ni archivos de otros trabajos. La actualización del monitor automático falló: su configuración no se da por actualizada.

El siguiente contraste decisivo es admitir el escrutinio general y CERA con sus denominadores y listas por circunscripción, y evaluar los errores firmados sin reescribir la historia. Después se podrán diseñar correcciones fuera de muestra; no cabe afirmar ahora qué mecanismo causó cada error.
