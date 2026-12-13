#!/usr/bin/env python3
import os, re, random
from collections import defaultdict, Counter

HASH_CONGELADO = "69093910a208f266a620414c65391267284528fe6ec33563a7e799103489e6e76"
PREF = r"(?:qok|qot|qo|ot|ok|ol|or|al|ar|yk|yt|ch|sh|d|s|y|o|l|r)?"
CONS = r"(?:tsh|kch|tch|pch|fch|ckh|cth|cph|cfh|ch|sh|k|t|p|f|r|d|s|n|m|g|q)"
VOC  = r"(?:aiiin|aiin|ain|oiin|eeo|ee|eo|o|a|e|i|y)"
SILABA = r"(?:" + CONS + r"?" + VOC + r")"
SUF  = r"(?:edy|dy|ey|hy|ky|ly|ry|ty|ol|or|al|ar|am|an|os|es|aiin|oiin|ain|in|y|s|n|m|l|r)?"
PATRON_V21 = re.compile(r"^" + PREF + SILABA + r"{1,2}" + SUF + r"$")
def main():
    base = os.path.dirname(os.path.abspath(__file__))
    ruta_eva = os.path.join(base, "datos_abiertos", "transcriptor_masivo_voynich.txt")
    folios_b = defaultdict(list)
    with open(ruta_eva, "r", encoding="utf-8", errors="ignore") as f:
        for linea in f:
            m = re.match(r"^f((?:10[3-9]|11[0-6])[rv])\.", linea.strip(), re.I)
            if m:
                fol = m.group(1).lower()
                partes = linea.strip().split("|")
                txt = partes[1] if len(partes) > 1 else "" 
                pals = [p.strip(".,-!?'") for p in re.split(r"[.\s]+", txt) if p.strip(".,-!?'").isalpha() and p.lower() != "farmaceutico"]
                folios_b[fol].extend([p.lower() for p in pals])
    tot_t, tot_v, qok_t, qot_t = 0, 0, 0, 0
    residuos = Counter()
    print(f"=== EXTENSIÓN CURRIER B (f103r-f116v) | SHA-256: {HASH_CONGELADO[:16]}... ===")
    for fol in sorted(folios_b.keys()):
        toks = folios_b[fol]
        val = sum(1 for t in toks if PATRON_V21.match(t))
        tot_t += len(toks); tot_v += val
        qok_t += sum(1 for t in toks if t.startswith("qok"))
        qot_t += sum(1 for t in toks if t.startswith("qot"))
        for t in toks:
            if not PATRON_V21.match(t): residuos[t] += 1
        print(f"  f{fol:<5} | N={len(toks):<4} | Ajuste v2.1: {(val/len(toks))*100:5.1f}% ({val}/{len(toks)})")
    tasa = (tot_v / tot_t) * 100
    print(f"\n>> GLOBAL CURRIER B (f103r-f116v): {tasa:.2f}% ({tot_v}/{tot_t} tokens en {len(folios_b)} folios)")
    print(f">> OPERADORES: qok- = {(qok_t/tot_t)*100:.2f}% ({qok_t}) | qot- = {(qot_t/tot_t)*100:.2f}% ({qot_t}) | Total qok/qot = {((qok_t+qot_t)/tot_t)*100:.2f}%")
    random.seed(42)
    pool = list("".join(t for f in folios_b for t in folios_b[f]))
    longs = [len(t) for f in folios_b for t in folios_b[f]]
    azar = [sum(1 for l in longs if PATRON_V21.match("".join(random.choice(pool) for _ in range(l)))) / len(longs) * 100 for _ in range(1000)]
    sup = sum(1 for a in azar if a >= tasa)
    print(f">> MONTE CARLO (N=1000, seed=42): Azar={sum(azar)/1000:.2f}% | p < {(sup+1)/1001:.4f}")
    print("\n>> TOP 20 RESIDUOS EN CURRIER B:", residuos.most_common(20))

if __name__ == "__main__":
    main()
