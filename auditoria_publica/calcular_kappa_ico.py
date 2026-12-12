#!/usr/bin/env python3
import os, csv

def cohen_kappa(y1, y2):
    n = len(y1)
    po = sum(1 for a, b in zip(y1, y2) if a == b) / n
    p1_a = sum(1 for a in y1 if a == 1) / n
    p1_b = sum(1 for b in y2 if b == 1) / n
    pe = (p1_a * p1_b) + ((1 - p1_a) * (1 - p1_b))
    return po, pe, (po - pe) / (1 - pe) if pe < 1 else 1.0

base = os.path.dirname(os.path.abspath(__file__))
eval_a, eval_b = [], []
with open(os.path.join(base, "rubrica_ico_kappa.csv"), encoding="utf-8") as f:
    for row in csv.DictReader(f):
        for c in ["RAIZ", "TALLO", "FLOR"]:
            eval_a.append(int(row[f"EVAL_A_{c}"]))
            eval_b.append(int(row[f"EVAL_B_{c}"]))

po, pe, k = cohen_kappa(eval_a, eval_b)
print(f"=== CONCORDANCIA INTER-EVALUADOR ICO (N={len(eval_a)} rasgos) ===")
print(f"Acuerdo observado (Po): {po*100:.2f}% | Azar (Pe): {pe*100:.2f}% | Kappa (k): {k:.4f}")
