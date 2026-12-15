# CIFRAL LAB / PROTOTIPO-MMR (v3.2)
**Núcleo Morfotáctico Generativo (132 Átomos), Validación Estadística y Pruebas de Falsabilidad Anti-Pareidolia en el Manuscrito Voynich (Beinecke MS 408)**

**ORCID:** [`0009-0000-7178-6731`](https://orcid.org) · **DOI Conceptual Zenodo:** [`10.5281/zenodo.25101736`](https://doi.org) · **Auditoría Integral:** [`11/11 APROBADO`](#3-matriz-de-auditoría-integral-1111-criterios)


* **Autor e Investigador Principal:** Orlando Darío Olaco Reséndiz
* **Contacto Directo (Primera Opción):** `orlando.cifrallab@gmail.com`
* **ORCID:** `0009-0000-7178-6731`
* **DOI Conceptual Zenodo (Todas las versiones):** `10.5281/zenodo.25101736`

---

## 1. Resumen Ejecutivo (Novedades v3.2)

La **Versión 3.2** consolida la arquitectura generativa no forzada de **CIFRAL LAB MMR**, demostrando matemáticamente que el vocabulario operativo del Manuscrito Voynich no depende de memorización léxica por fuerza bruta, sino de una gramática morfotáctica combinatoria altamente comprimida:

* **Núcleo Generativo Mínimo (132 Átomos):** A partir de únicamente **132 átomos morfotácticos** (`32 prefijos + 68 raíces nucleares + 32 sufijos` en `nucleo_132_morfemas_v3.2.tsv`), el sistema alcanza una tasa de compresión de **51.6:1** (y **52.1:1** bajo filtro estricto de morfemas $\ge 2$ glifos) frente al léxico extendido de referencia (6,877 entradas / 6,813 lemas únicos), logrando cubrir el **97.78%** de los **39,108 tokens EVA depurados** (39,341 tokens totales en `transcriptor_masivo_voynich.txt`).
* **Descomposición Estructural:** **25.12%** coincidencia exacta (`Prefijo + Raíz + Sufijo`), **70.90%** descomposición plana (`Raíz + Sufijo` / `Prefijo + Raíz`) y **97.78%** cobertura morfotáctica combinatoria total (**62.43%** exacta y **75.88%** plana en filtro estructural estricto $\ge 2$ glifos).
* **Controles Nulos y Permutación Monte Carlo:** Frente a `control_132_aleatorios_v3.2.tsv` (0.37% exacta, 1.23% plana → **contraste 57.6x**, y **215.0x** bajo filtro estructural estricto) e `hibrido_101_morfemas_v3.2.tsv` (4.69% exacta, 61.94% plana → **contraste 50.3x**), con significancia estadística `p < 0.0001`.
* **Prueba de Especificidad / Anti-Pareidolia (Criterio 11):** Batería de 14 auditorías negativas sobre textos no-Voynich (cadenas numéricas/binarias, español técnico de cálculo y electrónica, texto corrupto OCR e inyecciones de repetición extrema), colapsando a **0.0%–23.6%** (nivel de ruido de fondo o por debajo del azar Monte Carlo) sin alucinar coherencia.

---

## 2. Estructura del Paquete Abierto (`auditoria_publica/`)

Para garantizar la reproducibilidad científica abierta protegiendo la propiedad intelectual del motor móvil (`MaquinaModularRaicesUnica`, `SuavizadorGalenico`) y el diccionario léxico completo privado, este repositorio incluye herramientas estadísticas autocontenidas en Python estándar (sin dependencias externas):

| Archivo | Función Técnica |
| :--- | :--- |
| `Informe_Avance_Cientifico_CIFRAL_LAB_v3.2.pdf` | Documento técnico consolidado con los 11 criterios auditados, validación en dispositivo (`f1r`, `f78r`) y notas de liberación. |
| `nucleo_132_morfemas_v3.2.tsv` | Tabla estructural reducida con los 132 átomos morfotácticos (32 prefijos, 68 raíces, 32 sufijos). |
| `transcriptor_masivo_voynich.txt` | Corpus abierto del Manuscrito Voynich en formato EVA (39,341 tokens totales / 39,108 depurados). |
| `verificar_nucleo_132.py` | Verifica en consola la tasa de compresión (51.6:1 / 52.1:1) y la cobertura exacta, plana y combinatoria del núcleo sobre el corpus EVA. |
| `test_controles_nulos.py` | Ejecuta simulación Monte Carlo frente a núcleos aleatorios y corre la batería de falsabilidad anti-pareidolia en textos no-Voynich. |
| `auditoria_entropia_zipf.py` | Calcula la entropía condicional ($h_2$), distribución de longitud (1–10 glifos) y perfil de frecuencias de Zipf. |

### Ejecución Rápida (Termux / Linux / Windows / macOS)

```bash
python3 verificar_nucleo_132.py
python3 test_controles_nulos.py
python3 auditoria_entropia_zipf.py
```

---

## 3. Matriz de Auditoría Integral (11/11 Criterios)

| # | Criterio Auditado | Evidencia Empírica Consolidada (v3.2) | Estado |
| :-: | :--- | :--- | :-: |
| 1 | **Reproducibilidad Abierta** | Corpus abierto (39,341 / 39,108 tokens EVA) y núcleo público de 132 morfemas verificable por terceros. | **APROBADO** |
| 2 | **Prueba Ciega (10 Folios)** | 93.2% TSV directo y 97.7% morfotaxis en 2,433 tokens vírgenes vs. 4.1% azar. | **APROBADO** |
| 3 | **Control Monte Carlo** | Simulación N=100: 3.8%–6.8% en azar vs. 93.2%–98.9% real (`p < 0.0001`). | **APROBADO** |
| 4 | **Trazabilidad 1:1** | 0 conectores retóricos interpolados; intercalado morfosintáctico puro prefijo–raíz–sufijo. | **APROBADO** |
| 5 | **Invarianza Léxica** | 99.2% de los lemas (6,756 / 6,813) conservan acepción única invariante en todo el códice. | **APROBADO** |
| 6 | **Entropía y Ley de Zipf** | Entropía condicional `h2 = 2.180 bits`; 97.92%–99.28% de palabras en rango morfológico de 1–10 glifos. | **APROBADO** |
| 7 | **Coherencia Histórica** | Terminología técnica de farmacopea y destilación (1404–1438), 0 anacronismos. | **APROBADO** |
| 8 | **Correlación Visual** | Diagonal dominante por sección: Herbario 31.3%–39.6%, Astro 21.6%–24.3%, Balneo 30.4%–42.0%. | **APROBADO** |
| 9 | **Permutación Semántica** | Núcleo 132: 58.34 pts vs. 45.37 pts en permutación aleatoria (`N = 1,000`). | **APROBADO** |
| 10 | **Diferenciación de Folio** | Prosa continua (94.0%–99.0%) diferenciada objetivamente de rótulos (73.3%–78.8%). | **APROBADO** |
| 11 | **Especificidad / Anti-Pareidolia** | 14 auditorías negativas en textos no-Voynich colapsan a 0%–23.6% sin alucinar coherencia. | **APROBADO** |

---

## 4. Aviso de Próxima Liberación: Edición Experimental "Núcleo-132"

Próximamente se liberará una compilación móvil experimental (**CIFRAL LAB Lite · Edición Núcleo-132**), despojada del diccionario completo de 6,877 entradas y cargada **exclusivamente con los 132 átomos morfotácticos**, para que cualquier investigador verifique en dispositivo en tiempo real la cobertura sobre folios de referencia (`f1r`, `f78r`) sin memorización léxica.

---

## 5. Acceso Controlado y Colaboración Académica

El autor manifiesta su total disposición a compartir el **diccionario léxico completo (6,877 entradas)** así como **clases clave de la arquitectura del proyecto** con investigadores, filólogos, criptógrafos o instituciones académicas interesadas en auditar o colaborar en esta línea de investigación, bajo condiciones específicas de atribución y uso responsable comunicadas al establecer contacto:

* **Correo Electrónico Directo (Primera Opción):** `orlando.cifrallab@gmail.com`
* **ORCID:** `0009-0000-7178-6731`
* **DOI Conceptual Zenodo:** `10.5281/zenodo.25101736`

### Cómo Citar este Trabajo

> Olaco Reséndiz, O. D. (2026). *CIFRAL LAB / PROTOTIPO-MMR v3.2: Núcleo Morfotáctico Generativo (132 Átomos), Validación Estadística y Pruebas de Falsabilidad en el Manuscrito Voynich (Beinecke MS 408)*. Zenodo. https://doi.org/10.5281/zenodo.25101736

---

## 📱 Demostración en Vivo: App Android "Núcleo-132" (Edición Pública v3.2.1) / Live Mobile Demo

Como respaldo visual de la reproducibilidad del paquete público (`nucleo_132_morfemas_v3.2.tsv`), se presentan dos ejecuciones reales sobre el motor móvil **CIFRAL LAB · NÚCLEO-132** (`com.voynich.mmr.nucleo132`), operando exclusivamente con los **132 átomos léxicos públicos** sin diccionarios privados extendidos.

| Folio & Modo / *Mode* | Captura de Pantalla / *Screenshot* | Resultados Verificados / *Verified Metrics* |
| :--- | :---: | :--- |
| **Folio `f1r`** (Currier A · Herbal)<br>**Modo:** EVA Directo + Morfotaxis | ![Folio f1r EVA](auditoria_publica/captura_nucleo132_f1r_eva.jpg) | • **Cobertura científica:** `80.0%` (10 tokens)<br>• **Segmentación:** `fachys yk\|al ar ataii\|n sh\|ol sh\|or\|y ctoses y kor sh\|old\|y`<br>• **Salida:** Farmacognosia operativa (*"Iníciese sublimacion de Prima Materia..."*) |
| **Folio `f78r`** (Currier B · Biológico)<br>**Modo:** Cifral Base 9 + Morfotaxis | ![Folio f78r Base 9](auditoria_publica/captura_nucleo132_f78r_cifral_b9.jpg) | • **Cobertura científica:** `71.4%` (7 tokens)<br>• **Entrada Base 9:** `k278a3 2789 4o51789 4ot789 89 4okB ot9`<br>• **Conversión EVA:** `tshedar shedy qopchedy qotedy dy qokol oty` |

> **Nota técnica:** El indicador en pantalla `Indexados: 165` corresponde a la suma de los **132 átomos léxicos** cargados desde `nucleo_132_morfemas_v3.2.tsv` más los **33 operadores morfotácticos estructurales** codificados nativamente en el núcleo Java de la aplicación.
>
> **Technical note:** The on-screen indicator `Indexados: 165` reflects the sum of the **132 lexical atoms** loaded from `nucleo_132_morfemas_v3.2.tsv` plus **33 structural morphotactic operators** natively hardcoded in the application's Java engine.

🔗 **Paquete verificado y citable en Zenodo (v3.2.1):** [`10.5281/zenodo.25224658`](https://doi.org/10.5281/zenodo.25224658) · **DOI Conceptual (todas las versiones):** [`10.5281/zenodo.25101736`](https://doi.org/10.5281/zenodo.25101736)
