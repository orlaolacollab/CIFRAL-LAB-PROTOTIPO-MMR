#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CIFRAL LAB / PROTOTIPO-MMR (v3.0) — Auditoría Estadística y Prueba Ciega
Autor: Orlando Dario Olaco Resendiz | DOI: 10.5281/zenodo.25101736
"""
import os, re, glob, random
from collections import defaultdict

HASH_CONGELADO = "69093910a208f266a620414c65391267284528fe6ec33563a7e799103489e6e76"
FOLIOS_VIRGENES = ["f25v", "f39r", "f45v", "f51v", "f52v", "f90v1", "f94v", "f95r2", "f95v2", "f96v"]

# Gramática v2.1: Prefijo + 1 o 2 núcleos silábicos EVA + Sufijo
PREF = r'(?:qok|qot|qo|ok|ot|ol|or|al|ar|yk|yt|ch|sh|d|s|y|o|l|r)?'
CONS = r'(?:tsh|kch|tch|pch|fch|ckh|cth|cph|cfh|ch|sh|k|t|p|f|l|r|d|s|m|n|g|q)'
VOC  = r'(?:aiiin|aiin|oiin|ain|ee|eo|e|o|a|i|y)'
SILABA = r'(?:' + CONS + VOC + r'?|' + VOC + r')'
SUF  = r'(?:edy|dy|ey|hy|ky|ly|ry|ty|ol|or|al|ar|am|an|os|es|aiin|oiin|ain|in|y|s|m|n|l|r)?'
PATRON_V21 = re.compile(r'^' + PREF + SILABA + r'{1,2}' + SUF + r'$')

def main():
    base = os.path.dirname(os.path.abspath(__file__))
    ruta_eva = os.path.join(base, "datos_abiertos", "transcriptor_masivo_voynich.txt")
    dir_ctrl = os.path.join(base, "controles_negativos")

    print("=== AUDITORÍA REPRODUCIBLE v3.0 — CIFRAL LAB / PROTOTIPO-MMR ===")
    print(f"SHA-256 Congelado: {HASH_CONGELADO}\n")

    tokens_virgenes = defaultdict(list)
    with open(ruta_eva, "r", encoding="utf-8", errors="ignore") as f:
        for linea in f:
            m = re.match(r'^<?(f\d{1,3}[rv]\d?)[.>: ]', linea.strip(), re.IGNORECASE)
            if m and m.group(1).lower() in FOLIOS_VIRGENES:
                fol = m.group(1).lower()
                txt = re.sub(r'^<[^>]+>\s*|^f\d{1,3}[rv]\d?[.:\s]+|<[^>]*>|\[[^\]]*\]|\{[^}]*\}', '', linea.strip(), flags=re.I)
                pals = [p.strip(".,-=*!?").lower() for p in re.split(r'[.\s]+', txt) if p.strip(".,-=*!?").isalpha() and p.lower() != "farmaceutico"]
                tokens_virgenes[fol].extend(pals)

    total_toks, total_val = 0, 0
    for fol in FOLIOS_VIRGENES:
        toks = tokens_virgenes[fol]
        val = sum(1 for t in toks if PATRON_V21.match(t))
        total_toks += len(toks)
        total_val += val
        print(f"  - {fol:<6} | N={len(toks):<3} | Ajuste v2.1: {(val/len(toks))*100:5.1f}% ({val}/{len(toks)})")

    tasa_real = (total_val / total_toks) * 100
    print(f"\n  >> PROMEDIO HOLDOUT EVA PURO: {tasa_real:.2f}% ({total_val}/{total_toks})\n")

    for ruta in sorted(glob.glob(os.path.join(dir_ctrl, "*.txt"))):
        pals = [p for p in re.findall(r'[a-z]+', open(ruta, encoding="utf-8", errors="ignore").read().lower()) if len(p) >= 2][:1000]
        if len(pals) >= 100:
            v = sum(1 for p in pals if PATRON_V21.match(p))
            print(f"  - Control {os.path.basename(ruta):<24} | Falsos positivos: {(v/len(pals))*100:5.2f}%")

    random.seed(42)
    pool = list("".join(t for f in FOLIOS_VIRGENES for t in tokens_virgenes[f]))
    longs = [len(t) for f in FOLIOS_VIRGENES for t in tokens_virgenes[f]]
    N_SIM = 1000
    azar = [sum(1 for l in longs if PATRON_V21.match("".join(random.choice(pool) for _ in range(l)))) / len(longs) * 100 for _ in range(N_SIM)]
    sup = sum(1 for a in azar if a >= tasa_real)
    print(f"\n  >> MONTE CARLO (N={N_SIM}, seed=42): Azar={sum(azar)/N_SIM:.2f}% | p < {(sup+1)/(N_SIM+1):.4f}")

if __name__ == "__main__":
    main()
