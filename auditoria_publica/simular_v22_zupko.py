import os, re, glob

base = "/storage/emulated/0/Documents/CIFRAL_LAB_MASTER/02_Publicacion_y_GitHub_v3/CIFRAL_LAB_PUBLIC_RELEASE/auditoria_publica"
ruta_eva = os.path.join(base, "datos_abiertos", "transcriptor_masivo_voynich.txt")
dir_ctrl = os.path.join(base, "controles_negativos")

PREF = r"(?:qok|qot|qo|ot|ok|ol|or|al|ar|yk|yt|ch|sh|d|s|y|o|l|r)?"
CONS = r"(?:tsh|kch|tch|pch|fch|ckh|cth|cph|cfh|ch|sh|k|t|p|f|r|d|s|n|m|g|q)"
VOC  = r"(?:aiiin|aiin|ain|oiin|eeo|ee|eo|o|a|e|i|y)"
SILABA = r"(?:" + CONS + r"?" + VOC + r")"
SUF  = r"(?:edy|dy|ey|hy|ky|ly|ry|ty|ol|or|al|ar|am|an|os|es|aiiin|aiin|oiin|ain|in|y|s|n|m|l|r)?"
PATRON_V21 = re.compile(r"^" + PREF + SILABA + r"{1,2}" + SUF + r"$")
METROLOGIA_ZC = {"l", "r", "s", "ls", "dl", "qok", "qot"}

def es_valido_v22(tok, idx):
    if PATRON_V21.match(tok): return True
    if tok in {"qok", "qot"}: return True
    if tok in {"l", "r", "s", "ls", "dl"} and idx > 0: return True
    return False

tot_t, v21_ok, v22_ok = 0, 0, 0
with open(ruta_eva, encoding="utf-8", errors="ignore") as f:
    for linea in f:
        if not re.match(r"^f(?:10[3-9]|11[0-6])[rv]\.", linea.strip(), re.I): continue
        partes = linea.strip().split("|")
        if len(partes) < 2: continue
        pals = [p.strip(".,-!?'").lower() for p in re.split(r"[.\s]+", partes[1]) if p.strip(".,-!?'").isalpha()]
        for i, w in enumerate(pals):
            tot_t += 1
            if PATRON_V21.match(w): v21_ok += 1
            if es_valido_v22(w, i): v22_ok += 1

print(f"=== COMPARATIVA CURRIER B (f103r-f116v | N={tot_t}) ===")
print(f"  Gramática v2.1 (Congelada): {(v21_ok/tot_t)*100:.2f}% ({v21_ok}/{tot_t})")
print(f"  Gramática v2.2 (+Zupko-C.): {(v22_ok/tot_t)*100:.2f}% ({v22_ok}/{tot_t}) -> Ganancia: +{(v22_ok-v21_ok)/tot_t*100:.2f}%")
print("\n=== CONTROLES NEGATIVOS CON REGLA POSICIONAL v2.2 ===")
for ruta in sorted(glob.glob(os.path.join(dir_ctrl, "*.txt"))):
    pals = [p for p in re.findall(r"[a-z]+", open(ruta, encoding="utf-8", errors="ignore").read().lower()) if len(p) >= 1][:1000]
    ok = sum(1 for i, p in enumerate(pals) if es_valido_v22(p, i))
    print(f"  Control {os.path.basename(ruta):<24} | Falsos positivos v2.2: {(ok/len(pals))*100:5.2f}%")
