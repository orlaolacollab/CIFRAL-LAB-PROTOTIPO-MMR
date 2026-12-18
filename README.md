CIFRAL LAB · NÚCLEO-132 Public Edition (v3.6.0)

Autor: Orlando Darío Olaco Reséndiz (ORCID: 0009-0000-7178-6731)
Versión actual: 3.6.0 (publicada el 18 de diciembre de 2026)
DOI de la versión 3.6.0: https://doi.org/10.5281/zenodo.25371062
Concept DOI (todas las versiones): https://doi.org/10.5281/zenodo.25101736
Licencia: Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International (CC BY-NC-SA 4.0)

Novedades consolidadas (3.2.1 → 3.6.0)

Las iteraciones 3.3, 3.4 y 3.5 fueron compilaciones internas de laboratorio y se consolidan en la entrega pública 3.6.0:
• Auditoría de la regla paleográfica del 6: Se confirmó que el código no descarta ni recorta tokens EVA de seis caracteres. La regla del 6 (Estatutos Speziali, siglos XIV–XV) opera como expansión tironiana y de pausa en ExpansorFoneticoTironiano.java, mientras que ValidadorZipf.java reporta la métrica de Zipf bajo el identificador Regla 6.
• Subconjunto incremental datos_publicos/lote_ef_v3.6.tsv: 30 entradas deterministas en formato TOKEN_EVA | GLOSA_REAL | FUENTE | CODIGO, basadas en fuentes documentadas hasta el siglo XV (Synonyma de Simón de Génova, abreviaturas Mercantesca y tironianas, cirugía de Guy de Chauliac e iatromatemática de Bolonia y Padua).
• Normalización y pulido: Actualizaciones [PARC-v3.6] y [PULIDO-v3.6.1] en SuavizadorGalenico.java para normalizar pesos boticarios (escrúpulos, dracmas, granos, onzas), limpiar paréntesis anidados y retirar partículas sueltas, junto con codicologia_voynich_v34.json.
• Integridad verificable: Los archivos publicados en el lanzamiento v3.6.0 y en Zenodo cuentan con el manifiesto SELLO_INTEGRIDAD_SHA256_v3.6.txt.

Alcance reservado

El paquete público incluye únicamente el núcleo verificable (prototipo-nucleo132) y el lote incremental de 30 entradas. El diccionario maestro íntegro (6,905 entradas) y los motores privados de exportación masiva y maquetación permanecen bajo resguardo exclusivo del autor.
