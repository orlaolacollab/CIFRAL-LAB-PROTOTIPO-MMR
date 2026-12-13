# CIFRAL LAB / PROTOTIPO-MMR (v3.1)
**Arquitectura Morfotáctica, Fonética Posicional M-APAM, Paleografía Tironiana y Metrología Boticaria en el Manuscrito Voynich (Beinecke MS 408)**

- **Autor:** Orlando Darío Olaco Reséndiz ([ORCID: 0009-0000-7178-6731](https://orcid.org))
- **DOI Conceptual (Todas las versiones):** [10.5281/zenodo.25101736](https://doi.org)
- **DOI Versión 3.1 (2026-12-13):** [10.5281/zenodo.25165864](https://doi.org)
- **Licencia:** CC BY 4.0 Internacional

## Resumen de Resultados Validados
1. **Núcleo Congelado v3.0 (`SHA-256: 69093910a208f266a620414c65391267284528fe6ec33563a7e799103489e6e76`):**
   - Ajuste morfotáctico en 10 folios vírgenes: **90.95%** vs. azar Monte Carlo (`p < 0.0010`).
   - Concordancia inter-anotador (Índice ICO, N = 30): **Cohen's κ = 0.8667**.
   - Base léxica indexada: **6,818+ entradas** + Regla Paleográfica Speziali del número 6 (Base 9).
2. **Extensión Currier B y Capa Metrológica Zupko–Cappelli (v3.1):**
   - Evaluación ciega (*Zero-Shot*) en los 24 folios de recetas (`f103r–f116v`, N = 10,806 tokens): **85.71%** de ajuste morfotáctico sin reentrenamiento (`p < 0.0010`) y densidad de operadores `qok-`/`qot-` del **13.95%**.
   - Test posicional basado en Zupko (1981) y Cappelli (1929): identificación de siglas ponderales internas/finales (`l`, `r`, `s`, `ls`, `dl`) y operadores proclíticos separados (`qok`, `qot`), elevando la cobertura en Currier B a **87.07% (+1.36%)** sin inflar falsos positivos en controles negativos.

## Ejecución de la Auditoría Reproducible
```bash
python3 auditoria_publica/auditoria_reproducible_mmr.py
python3 auditoria_publica/extension_currier_b_v31/evaluar_currier_b.py
python3 auditoria_publica/extension_currier_b_v31/simular_v22_zupko.py
```
