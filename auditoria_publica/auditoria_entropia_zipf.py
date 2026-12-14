#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CIFRAL LAB MMR v3.2 - Auditoría Pública 3: Entropía Condicional (h2) y Ley de Zipf
Autor: Orlando Darío Olaco Reséndiz | ORCID: 0009-0000-7178-6731
DOI Zenodo: 10.5281/zenodo.25101737 | Contacto: orlando.cifrallab@gmail.com

Descripción:
  Calcula sobre el corpus abierto EVA:
    1. Entropía condicional de segundo orden h2 (bits por carácter).
    2. Distribución de longitud de palabra (verificando el rango 1-10 glifos).
    3. Perfil de frecuencias de Zipf (Top 15 tokens y estabilidad morfológica).
"""

import math
import sys
from collections import Counter, defaultdict
from verificar_nucleo_132 import cargar_corpus_eva

CORPUS_DEFAULT = "transcriptor_masivo_voynich.txt"


def calcular_entropia_h2(tokens):
    unigramas = Counter()
    bigramas = Counter()
    trigramas = Counter()

    for tok in tokens:
        w = f"^{tok}$"
        for i in range(len(w)):
            unigramas[w[i]] += 1
            if i + 1 < len(w):
                bigramas[w[i:i+2]] += 1
            if i + 2 < len(w):
                trigramas[w[i:i+3]] += 1

    total_tri = sum(trigramas.values())
    h2 = 0.0
    for tri, count_tri in trigramas.items():
        bi = tri[:2]
        count_bi = bigramas[bi]
        p_tri = count_tri / total_tri
        p_cond = count_tri / count_bi
        h2 -= p_tri * math.log2(p_cond)
    return h2


def main():
    ruta_corpus = sys.argv[1] if len(sys.argv) > 1 else CORPUS_DEFAULT

    print("=" * 72)
    print("CIFRAL LAB MMR v3.2 - AUDITORÍA DE ENTROPÍA CONDICIONAL (h2) Y LEY DE ZIPF")
    print("Autor: Orlando Darío Olaco Reséndiz | ORCID: 0009-0000-7178-6731")
    print("=" * 72)

    _, depurados = cargar_corpus_eva(ruta_corpus)
    h2 = calcular_entropia_h2(depurados)

    en_rango_1_10 = sum(1 for t in depurados if 1 <= len(t) <= 10)
    pct_rango = (en_rango_1_10 / max(1, len(depurados))) * 100.0

    frecuencias = Counter(depurados)
    vocab_unico = len(frecuencias)

    print(f"Tokens EVA analizados          : {len(depurados):,}")
    print(f"Vocabulario único (tipos)      : {vocab_unico:,}")
    print(f"Entropía Condicional h2        : {h2:.3f} bits/carácter")
    print(f"Palabras en rango 1–10 glifos  : {pct_rango:.2f}% ({en_rango_1_10:,} / {len(depurados):,})")
    print("-" * 72)
    print("DISTRIBUCIÓN LEY DE ZIPF (TOP 12 TOKENS MÁS FRECUENTES):")
    max_freq = frecuencias.most_common(1)[0][1] if frecuencias else 1
    for rango, (tok, freq) in enumerate(frecuencias.most_common(12), start=1):
        barra = "█" * int((freq / max_freq) * 28)
        print(f"  #{rango:02d}  {tok:<10} | {freq:5d} | {barra}")
    print("=" * 72)


if __name__ == "__main__":
    main()
