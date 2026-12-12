Auditoría Estadística y Prueba Ciega (Blind Holdout) — CIFRAL LAB / PROTOTIPO-MMR

Este directorio contiene el paquete de reproducibilidad abierta asociado al preprint científico:
Olaco Reséndiz, O. D. (2026). Arquitectura Morfotáctica, Fonética Posicional M-APAM y Congruencia Iconográfica (Índice ICO) en el Manuscrito Voynich (Beinecke MS 408). Zenodo. https://doi.org/10.5281/zenodo.25101737

1. Ejecución Rápida (Sin dependencias externas)

Requiere únicamente Python 3.8+. Desde esta carpeta, ejecute:
```bash
python3 auditoria_reproducible_mmr.py
```

2. Protocolo Auditado y Sello de Integridad

• Hash SHA-256 del Corpus Léxico Congelado (6,849 entradas): 69093910a208f266a620414c65391267284528fe6ec33563a7e799103489e6e76
• Lote Virgen (Holdout Set): 10 folios (f25v, f39r, f45v, f51v, f52v, f90v1, f94v, f95r2, f95v2, f96v; 894 tokens totales) sin citas previas en el léxico ni en el código fuente.
• Prueba de Ablación: Evalúa exclusivamente la gramática morfotáctica <Prefijo | Raíz | Vocal | Sufijo> sin búsqueda en diccionarios memorizados (62.64% de ajuste frente a 6.03% al azar, \(p < 0.0010\) con \(N = 1,000\)).
• Controles Negativos y Residuos: Documenta explícitamente tanto el rechazo en italiano (4.00%) y lenguas no relacionadas (0.60%), como los falsos positivos estructurales en latín medieval (21.50%), los residuos vocálicos pendientes (37.36%, ej. qokaiin, aiin) y el resultado nulo (\(p = 0.41426\)) entre folios botánicos y farmacéuticos Currier A.

3. Estructura de Archivos

• auditoria_reproducible_mmr.py: Script determinista con semilla aleatoria fija (seed=42).
• datos_abiertos/transcriptor_masivo_voynich.txt: Transcripción en alfabeto EVA utilizada.
• datos_abiertos/reporte_folios_virgenes.txt: Auditoría completa de los 224 folios analizables.
• controles_negativos/: Textos históricos comparativos para pruebas de falsabilidad.
