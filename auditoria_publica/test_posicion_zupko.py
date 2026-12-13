import re
from collections import defaultdict

ruta = "/storage/emulated/0/Documents/CIFRAL_LAB_MASTER/02_Publicacion_y_GitHub_v3/CIFRAL_LAB_PUBLIC_RELEASE/auditoria_publica/datos_abiertos/transcriptor_masivo_voynich.txt"
objetivos = {"r", "l", "s", "ls", "dl", "qok", "qot"}
pos = defaultdict(lambda: {"Inicio": 0, "Medio": 0, "Final": 0, "Total": 0})
ejemplos = defaultdict(list)

with open(ruta, encoding="utf-8", errors="ignore") as f:
    for linea in f:
        if not re.match(r"^f(?:10[3-9]|11[0-6])[rv]\.", linea.strip(), re.I):
            continue
        partes = linea.strip().split("|")
        if len(partes) < 2: continue
        pals = [p.strip(".,-!?'").lower() for p in re.split(r"[.\s]+", partes[1]) if p.strip(".,-!?'").isalpha()]
        n = len(pals)
        for i, w in enumerate(pals):
            if w in objetivos:
                zona = "Inicio" if i == 0 else ("Final" if i == n - 1 else "Medio")
                pos[w][zona] += 1
                pos[w]["Total"] += 1
                if len(ejemplos[w]) < 2:
                    ejemplos[w].append(f"{partes[0].split(',')[0]} [{zona}]: {' '.join(pals[max(0,i-2):min(n,i+3)])}")

print("=== TEST POSICIONAL ZUPKO-CAPPELLI (f103r-f116v) ===")
for w in ["r", "l", "s", "ls", "dl", "qok", "qot"]:
    d = pos[w]
    print(f"Token '{w:<3}' | Total={d['Total']:<2} | Inicio={d['Inicio']:<2} | Medio={d['Medio']:<2} | Final={d['Final']:<2}")
print("\n=== EJEMPLOS EN CONTEXTO ===")
for w in ["r", "l", "s", "ls", "qok", "qot"]:
    for ej in ejemplos[w]: print(" ", ej)
