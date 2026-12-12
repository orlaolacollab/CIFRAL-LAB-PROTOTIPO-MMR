#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CIFRAL LAB / PROTOTIPO-MMR — Auditoría Estadística y Prueba Ciega (Blind Holdout)
Autor: Orlando Dario Olaco Resendiz | DOI: 10.5281/zenodo.25101737
"""
import os, re, glob, random
from collections import defaultdict, Counter

HASH_CONGELADO = "69093910a208f266a620414c65391267284528fe6ec33563a7e799103489e6e76"
FOLIOS_VIRGENES = ["f25v", "f39r", "f45v", "f51v", "f52v", "f90v1", "f94v", "f95r2", "f95v2", "f96v"]

PREFIJOS = ("qok", "qot", "qo", "ch", "sh", "y", "o", "d", "s", "l", "r")
RAICES = ("ched", "shed", "kch", "tch", "pch", "fch", "ckh", "cth", "cph", "cfh", "ch", "sh", "k", "t", "p", "f", "l", "r", "d", "s", "m", "n")
VOCALES = ("aiin", "aiiin", "ain", "ee", "e", "o", "a", "i", "y")
SUFIJOS = ("edy", "dy", "ey", "hy", "ky", "ly", "ry", "ty", "ol", "or", "al", "ar", "am", "an", "aiin", "ain", "in", "y", "s", "m", "n", "l", "r")

PATRON = re.compile(
    r'^(?P<pref>' + '|'.join(PREFIJOS) + r')?'
    r'(?P<raiz>' + '|'.join(RAICES) + r')'
    r'(?P<voc>' + '|'.join(VOCALES) + r')?'
    r'(?P<suf>' + '|'.join(SUFIJOS) + r')?$'
)

def clasificar(token):
    m = PATRON.match(token)
    if not m:
        return "RESIDUO"
    g = m.groupdict()
    if g["pref"] in ("qok", "qot", "qo"):
        return "PROCESO_COCCION"
    if g["suf"] in ("ol", "or", "al", "ar") or g["voc"] in ("o", "ee", "aiin"):
        return "VEHICULO_DESTILADO"
    return "SUSTRATO_MATERIA"

def main():
    base = os.path.dirname(os.path.abspath(__file__))
    ruta_eva = os.path.join(base, "datos_abiertos", "transcriptor_masivo_voynich.txt")
    dir_ctrl = os.path.join(base, "controles_negativos")

    print("=== AUDITORÍA REPRODUCIBLE CIFRAL LAB / PROTOTIPO-MMR ===")
    print(f"Sello SHA-256 Diccionario Congelado: {HASH_CONGELADO}\n")

    tokens_virgenes = defaultdict(list)
    with open(ruta_eva, "r", encoding="utf-8", errors="ignore") as f:
        for linea in f:
            m = re.match(r'^<?(f\d{1,3}[rv]\d?)[.>: ]', linea.strip(), re.IGNORECASE)
            if m and m.group(1).lower() in FOLIOS_VIRGENES:
                fol = m.group(1).lower()
                txt = re.sub(r'^<[^>]+>\s*|^f\d{1,3}[rv]\d?[.:\s]+|<![^>]*>|\{[^}]*\}', '', linea.strip(), flags=re.I)
                pals = [p.strip(".,-=*!?").lower() for p in re.split(r'[.\s]+', txt) if p.strip(".,-=*!?").isalpha()]
                tokens_virgenes[fol].extend(pals)

    total_toks, total_val = 0, 0
    bot_coc, rec_coc = [], []
    print("1. ABLACIÓN LÉXICA EN FOLIOS VÍRGENES (SOLO REGLAS GRAMATICALES):")
    for fol in FOLIOS_VIRGENES:
        toks = tokens_virgenes[fol]
        cats = Counter(clasificar(t) for t in toks)
        val = len(toks) - cats["RESIDUO"]
        total_toks += len(toks)
        total_val += val
        pct = (val / len(toks)) * 100
        pct_coc = (cats["PROCESO_COCCION"] / len(toks)) * 100
        (bot_coc if int(re.search(r'\d+', fol).group()) <= 65 else rec_coc).append(pct_coc)
        print(f"  - {fol:<6} | N={len(toks):<3} | Ajuste: {pct:5.1f}% ({val}/{len(toks)}) | Cocción: {pct_coc:4.1f}%")

    tasa_real = (total_val / total_toks) * 100
    print(f"\n  >> PROMEDIO HOLDOUT VIRGEN: {tasa_real:.2f}% ({total_val}/{total_toks})\n")

    print("2. FALSABILIDAD CONTRA CONTROLES NEGATIVOS HISTÓRICOS:")
    for ruta in sorted(glob.glob(os.path.join(dir_ctrl, "*.txt"))):
        pals = [p for p in re.findall(r'[a-z]+', open(ruta, encoding="utf-8", errors="ignore").read().lower()) if len(p) >= 2][:1000]
        if len(pals) >= 100:
            v = sum(1 for p in pals if PATRON.match(p))
            print(f"  - {os.path.basename(ruta):<30} | Falsos positivos: {(v/len(pals))*100:5.2f}%")

    random.seed(42)
    pool = list("".join(t for f in FOLIOS_VIRGENES for t in tokens_virgenes[f]))
    longs = [len(t) for f in FOLIOS_VIRGENES for t in tokens_virgenes[f]]
    N_SIM = 1000
    azar = [sum(1 for l in longs if PATRON.match("".join(random.choice(pool) for _ in range(l)))) / len(longs) * 100 for _ in range(N_SIM)]
    sup = sum(1 for a in azar if a >= tasa_real)
    print(f"\n3. MONTE CARLO SINTÉTICO (N={N_SIM}, seed=42): Azar={sum(azar)/N_SIM:.2f}% | p < {(sup+1)/(N_SIM+1):.4f}")

    diff_real = abs(sum(rec_coc)/len(rec_coc) - sum(bot_coc)/len(bot_coc))
    todos = bot_coc + rec_coc
    N_PERM = 10000
    sup_p = sum(1 for _ in range(N_PERM) if abs(sum((p := random.sample(todos, len(todos)))[len(bot_coc):])/len(rec_coc) - sum(p[:len(bot_coc)])/len(bot_coc)) >= diff_real)
    print(f"4. PERMUTACIÓN SECCIONES VÍRGENES (N={N_PERM}): Diff={diff_real:.2f}% | p = {(sup_p+1)/(N_PERM+1):.5f}")

if __name__ == "__main__":
    main()
