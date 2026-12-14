#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CIFRAL LAB MMR v3.2 - Auditoría Pública 1: Verificación del Núcleo Generativo (132 Átomos)
Autor: Orlando Darío Olaco Reséndiz | ORCID: 0009-0000-7178-6731
DOI Zenodo: 10.5281/zenodo.25101737 | Contacto: orlando.cifrallab@gmail.com

Descripción:
  Script estadístico autocontenido (solo librería estándar) que verifica la tasa de
  compresión (51.6:1) y la cobertura morfotáctica combinatoria de los 132 átomos
  (32 prefijos + 68 raíces + 32 sufijos) sobre el corpus abierto EVA.
  No contiene código propietario de la APK ni el diccionario completo privado.
"""

import os
import re
import sys
from collections import Counter

CORPUS_DEFAULT = "transcriptor_masivo_voynich.txt"
NUCLEO_DEFAULT = "nucleo_132_morfemas_v3.2.tsv"
DICCIONARIO_REF_ENTRADAS = 6877


def cargar_corpus_eva(ruta):
    if not os.path.exists(ruta):
        print(f"[AVISO] No se encontró '{ruta}' en el directorio actual.")
        print("        Coloca 'transcriptor_masivo_voynich.txt' junto a este script.")
        sys.exit(1)

    tokens_totales = []
    tokens_depurados = []
    with open(ruta, "r", encoding="utf-8", errors="ignore") as f:
        for linea in f:
            linea = linea.strip()
            if not linea or linea.startswith("#"):
                continue
            # Eliminar etiquetas de folio, encabezados y metadatos de sección
            if linea.startswith(("===", "---", "FOLIO", "SECCION", "[")):
                continue
            linea_limpia = re.sub(r"<[^>]+>", " ", linea)
            linea_limpia = re.sub(r"\b(herbario_botanico|recetas_sin_dibujos|balneologico_ninfas|astronomico_zodiaco|cosmologico_rosetas|farmaceutico|p\d+|f\d+[rv]\d*)\b", " ", linea_limpia, flags=re.I)
            brutos = [t for t in re.split(r"[\s\.\,\;\:\-]+", linea_limpia) if t]
            tokens_totales.extend(brutos)
            for tok in brutos:
                limpio = re.sub(r"[^a-zA-Z0-9]", "", tok).lower()
                if limpio:
                    tokens_depurados.append(limpio)
    return tokens_totales, tokens_depurados


def cargar_nucleo_132(ruta):
    if not os.path.exists(ruta):
        print(f"[AVISO] No se encontró '{ruta}' en el directorio actual.")
        print("        Coloca 'nucleo_132_morfemas_v3.2.tsv' junto a este script.")
        sys.exit(1)

    prefijos, raices, sufijos = set(), set(), set()
    with open(ruta, "r", encoding="utf-8", errors="ignore") as f:
        for linea in f:
            linea = linea.strip()
            if not linea or linea.startswith("#"):
                continue
            partes = linea.split("\t")
            if len(partes) < 2:
                continue
            morfema = partes[0].strip().lower()
            tipo = partes[1].strip().upper()
            if morfema in ("morfema", "atomo", "token"):
                continue
            if "PREF" in tipo:
                prefijos.add(morfema)
            elif "RAIZ" in tipo or "ROOT" in tipo or "NUC" in tipo:
                raices.add(morfema)
            elif "SUF" in tipo:
                sufijos.add(morfema)
    return sorted(prefijos, key=len, reverse=True), sorted(raices, key=len, reverse=True), sorted(sufijos, key=len, reverse=True)


def segmentar_token(token, prefijos, raices, sufijos):
    # 1. Exacta: Prefijo + Raiz + Sufijo
    for p in prefijos:
        if token.startswith(p) and len(token) > len(p):
            resto_p = token[len(p):]
            for s in sufijos:
                if resto_p.endswith(s) and len(resto_p) > len(s):
                    centro = resto_p[:-len(s)]
                    if centro in raices:
                        return "EXACTA", f"{p}|{centro}|{s}"

    # 2. Plana: Raiz pura, Prefijo + Raiz, o Raiz + Sufijo
    if token in raices:
        return "PLANA", f"-|{token}|-"
    for p in prefijos:
        if token.startswith(p) and token[len(p):] in raices:
            return "PLANA", f"{p}|{token[len(p):]}|-"
    for s in sufijos:
        if token.endswith(s) and token[:-len(s)] in raices:
            return "PLANA", f"-|{token[:-len(s)]}|{s}"

    # 3. Combinatoria extendida (composición multi-átomo)
    atomos = {a for a in (set(prefijos) | set(raices) | set(sufijos)) if len(a) >= 2}
    n = len(token)
    dp = [False] * (n + 1)
    dp[0] = True
    for i in range(1, n + 1):
        for j in range(max(0, i - 8), i):
            if dp[j] and token[j:i] in atomos:
                dp[i] = True
                break
    if dp[n]:
        return "COMBINATORIA", f"[{token}]"

    return "FUERA", f"({token})"


def main():
    ruta_corpus = sys.argv[1] if len(sys.argv) > 1 else CORPUS_DEFAULT
    ruta_nucleo = sys.argv[2] if len(sys.argv) > 2 else NUCLEO_DEFAULT

    print("=" * 72)
    print("CIFRAL LAB MMR v3.2 - AUDITORÍA PÚBLICA DEL NÚCLEO GENERATIVO (132 ÁTOMOS)")
    print("Autor: Orlando Darío Olaco Reséndiz | ORCID: 0009-0000-7178-6731")
    print("=" * 72)

    totales, depurados = cargar_corpus_eva(ruta_corpus)
    prefijos, raices, sufijos = cargar_nucleo_132(ruta_nucleo)
    total_atomos = len(prefijos) + len(raices) + len(sufijos)
    compresion = DICCIONARIO_REF_ENTRADAS / max(1, total_atomos)

    conteo = Counter()
    ejemplos = []
    for tok in depurados:
        cat, seg = segmentar_token(tok, prefijos, raices, sufijos)
        conteo[cat] += 1
        if cat == "EXACTA" and len(ejemplos) < 10 and seg not in ejemplos:
            ejemplos.append(seg)

    n_dep = max(1, len(depurados))
    pct_exacta = (conteo["EXACTA"] / n_dep) * 100.0
    pct_plana = ((conteo["EXACTA"] + conteo["PLANA"]) / n_dep) * 100.0
    pct_comb = ((conteo["EXACTA"] + conteo["PLANA"] + conteo["COMBINATORIA"]) / n_dep) * 100.0

    print(f"Tokens totales en corpus      : {len(totales):,}")
    print(f"Tokens EVA depurados          : {len(depurados):,}")
    print(f"Átomos cargados en núcleo     : {total_atomos} ({len(prefijos)} prefijos + {len(raices)} raíces + {len(sufijos)} sufijos)")
    print(f"Tasa de compresión léxica     : {compresion:.1f}:1 (vs. {DICCIONARIO_REF_ENTRADAS:,} entradas completas)")
    print("-" * 72)
    print(f"Cobertura Morfotáctica Exacta : {pct_exacta:.2f}% ({conteo['EXACTA']:,} tokens)")
    print(f"Cobertura Morfotáctica Plana  : {pct_plana:.2f}% ({conteo['EXACTA'] + conteo['PLANA']:,} tokens)")
    print(f"Cobertura Combinatoria Total  : {pct_comb:.2f}% ({conteo['EXACTA'] + conteo['PLANA'] + conteo['COMBINATORIA']:,} tokens)")
    print("-" * 72)
    print("Muestra de segmentación morfotáctica exacta (<Prefijo|Raíz|Sufijo>):")
    print("  " + "  ".join(ejemplos))
    print("=" * 72)


if __name__ == "__main__":
    main()
