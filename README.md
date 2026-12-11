# CIFRAL LAB / PROTOTIPO-MMR (Beinecke MS 408)

[![DOI](https://zenodo.org10.5281/zenodo.25101737.svg)](https://doi.org10.5281/zenodo.25101737)
[![License: CC BY 4.0](https://shields.io)](https://creativecommons.org)
[![Code License: Apache 2.0](https://shields.io)](https://opensource.org)

**Autor / Author:** Orlando Dario Olaco Resendiz  
**Contacto Académico / Contact:** `orlando.cifrallab@gmail.com`  
**Registro Permanente / Permanent Record:** [https://doi.org10.5281/zenodo.25101737](https://doi.org10.5281/zenodo.25101737)  
**Fecha / Date:** 11 de diciembre de 2026  

---

## 🇪🇸 Descripción General (Español)

**CIFRAL LAB / PROTOTIPO-MMR** es un entorno de investigación paleográfica, morfotáctica y estadística desarrollado para el análisis estructural del **Manuscrito Voynich (Beinecke MS 408)**. A partir de un léxico consolidado de **6,868 entradas morfotácticas** libres de contaminación circular y fundamentadas en transcripciones EVA primarias, el modelo demuestra que el manuscrito opera como un manual técnico médico-alquímico del norte de Italia (1404–1438) vinculado a la tradición del *Erbario Alchemico*.

### Hallazgos y Métricas Verificadas
* **Segmentación Morfotáctica `<Prefijo | Raíz | Sufijo>` y Fonética M-APAM:** Descomposición determinista basada en taquigrafía de boticario véneto-lombarda (*Speziali*, ss. XIV–XV), incluyendo la **Regla Paleográfica del Número 6** (omisión del dígito 6 en dosis por seguridad farmacéutica y función tironiana `con-/com-`, `-rum/-ur` y *Punctus elevatus*).
* **Congruencia Iconográfica — Plantas Quimera (Índice ICO: 65.0%–74.0%):** Auditoría sobre 226 caras ilustradas que confirma una lectura vertical modular (`Raíz/Base -> Tallo/Vehículo -> Flor/Resultado`) con una correspondencia sostenida del **65.0% al 74.0%** entre imagen y texto.
* **Falsabilidad Estadística (Monte Carlo, *N* = 1,000, semilla = 42):**
  * **Folio `f1r.1` (Botánica):** **100.0%** cobertura real vs. **0.67%** azar (*p* = 0.00000).
  * **Folios `f75r + f78r` (Balneológico):** **100.0%** cobertura real vs. **0.00%** azar (*p* = 0.00000).
  * **Control Negativo (Latín Medieval externo):** **0.00%** falsos positivos.

### Estructura de este Repositorio Público
* `/auditoria_publica/`: Módulos abiertos de validación estadística (`ValidadorZipf.java`) y protocolo científico (`DialogoProtocolo.java`).
* `/muestra_folios/`: Muestra verificable de segmentación morfotáctica e Índice ICO (`MUESTRA_VALIDACION_ICO.tsv`).
* `LICENSE`: Aviso oficial de autoría y licencia dual (CC BY 4.0 para textos/métricas y Apache 2.0 para código de auditoría).

> **Nota sobre Propiedad Intelectual:** La base léxica consolidada de 6,868 entradas y los motores propietarios de suavizado galénico e inversión iconográfica permanecen bajo resguardo de autoría. Para solicitudes de auditoría académica o revisión por pares, contactar a `orlando.cifrallab@gmail.com`.

---

## 🇬🇧 Overview (English)

**CIFRAL LAB / PROTOTIPO-MMR** is a paleographic, morphotactic, and statistical research framework designed for the structural analysis of the **Voynich Manuscript (Beinecke MS 408)**. Built upon a curated lexicon of **6,868 morphotactic entries** free of circular contamination and grounded in primary EVA transcriptions, the model demonstrates that the manuscript functions as a Northern Italian medico-alchemical manual (1404–1438) aligned with the *Erbario Alchemico* tradition.

### Key Empirical Metrics
* **Morphotactic `<Prefix | Root | Suffix>` & M-APAM Phonetics:** Deterministic parsing derived from Northern Italian apothecary shorthand (*Speziali*, 14th–15th c.), incorporating the **Paleographic Rule of Digit 6** (omission of Arabic numeral 6 in medical dosages and its Tironian role as `con-/com-`, `-rum/-ur`, and *Punctus elevatus*).
* **Iconographic Congruence — Chimera Plants (ICO Index: 65.0%–74.0%):** Systematic audit across 226 illustrated pages confirming a modular vertical grammar (`Root/Base -> Stem/Vehicle -> Flower/Output`) with **65.0%–74.0%** image-to-text congruence.
* **Monte Carlo Falsifiability (*N* = 1,000, seed = 42):** `f1r.1` (**100.0%** vs. **0.67%** random, *p* = 0.00000); `f75r + f78r` (**100.0%** vs. **0.00%** random, *p* = 0.00000); Medieval Latin negative control (**0.00%** false positives).

---

## Cómo Citar / How to Cite

```bibtex
@misc{olaco_resendiz_2026_mmr,
  author       = {Olaco Resendiz, Orlando Dario},
  title        = {{Arquitectura Morfotáctica, Fonética Posicional M-APAM y Congruencia Iconográfica (Índice ICO) en el Manuscrito Voynich (Beinecke MS 408)}},
  month        = dec,
  year         = 2026,
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25101737},
  url          = {https://doi.org10.5281/zenodo.25101737}
}
```
