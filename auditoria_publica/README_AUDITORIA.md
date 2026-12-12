# Auditoría Estadística, Prueba Ciega y Concordancia ICO (v3.0) — CIFRAL LAB

Paquete de reproducibilidad abierta asociado al preprint científico:
> **Olaco Reséndiz, O. D. (2026).** *Arquitectura Morfotáctica, Fonética Posicional M-APAM y Congruencia Iconográfica (Índice ICO) en el Manuscrito Voynich (Beinecke MS 408)* (v3.0). Zenodo. https://doi.org

## 1. Ejecución Rápida
```bash
python3 auditoria_reproducible_mmr.py
python3 calcular_kappa_ico.py
```

## 2. Resultados Auditados (v3.0)
* **Sello SHA-256 Léxico Congelado (6,849 entradas):** `69093910a208f266a620414c65391267284528fe6ec33563a7e799103489e6e76`
* **Gramática v2.1 en Folios Vírgenes (Ablación Léxica):** **90.95%** de ajuste estructural sobre tokens EVA puros ($784/862$) sin diccionario ($p < 0.0010$, $N=1,000$), reduciendo falsos positivos en latín medieval al **19.30%**.
* **Concordancia Inter-Evaluador (Índice Kappa de Cohen):** **$\kappa = 0.8667$** (*concordancia casi perfecta*, acuerdo observado del **93.33%**, $42/45$ rasgos) entre dos evaluadores independientes a ciegas sobre 15 folios botánicos originales (`f1v`–`f8v`).
