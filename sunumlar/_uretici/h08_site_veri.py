# -*- coding: utf-8 -*-
"""site-vektor.json (bge-m3 vektörleri) → interaktif/src/veri/h08-anlam.json ve h08-rag.json (benzerlikler, 2B konumlar).
Kullanım (proje kökünden):  python3 sunumlar/_uretici/h08_site_veri.py <site-vektor.json yolu>     (numpy ister)"""
import json, sys
from pathlib import Path
import numpy as np
V = Path(__file__).resolve().parent.parent.parent / "interaktif/src/veri"
d = json.load(open(sys.argv[1], encoding="utf-8")); b = lambda x: (lambda a: a / np.linalg.norm(a, axis=1, keepdims=True))(np.array(x))
def uclu(a, c):
    k = lambda t: {t.lower()[i:i + 3] for i in range(len(t) - 2)}
    return round(len(k(a) & k(c)) / len(k(a) | k(c)), 3)
anlam, rag = {}, {}
for dil in ("tr", "en"):
    x = d[dil]; C, S = b(x["cumle_v"]), b(x["soru_v"]); T = np.vstack([C, S]); M = T - C.mean(0)
    _, sv, vt = np.linalg.svd(C - C.mean(0), full_matrices=False); P = M @ vt[:2].T; P = P / np.abs(P).max(0)
    anlam[dil] = {"cumle": x["cumle"], "soru": x["soru"], "cumle_xy": P[:len(C)].round(3).tolist(), "soru_xy": P[len(C):].round(3).tolist(),
                  "anlam": (S @ C.T).round(3).tolist(), "harf": [[uclu(s, c) for c in x["cumle"]] for s in x["soru"]], "pay": round(float((sv[:2] ** 2).sum() / (sv ** 2).sum()), 2)}
    Q = b(x["rag_soru_v"])
    rag[dil] = {"soru": x["rag_soru"], "belgeler": x["belgeler"], "parcalar": x["parcalar"], "benzerlik": {y: (Q @ b(v).T).round(3).tolist() for y, v in x["parca_v"].items()}}
(V / "h08-anlam.json").write_text(json.dumps(anlam, ensure_ascii=False), encoding="utf-8"); (V / "h08-rag.json").write_text(json.dumps(rag, ensure_ascii=False), encoding="utf-8")
if "-v" in sys.argv:
    for dil in ("tr", "en"):
        a = anlam[dil]; print("====", dil, "iki eksenin payı", a["pay"])
        for i, s in enumerate(a["soru"]):
            f = lambda m: " | ".join(f"{m[i][j]:.2f} {a['cumle'][j][:46]}" for j in np.argsort(-np.array(m[i]))[:3])
            print(f"{s}\n   anlam: {f(a['anlam'])}\n   harf : {f(a['harf'])}")
        r = rag[dil]
        for i, s in enumerate(r["soru"]):
            print("RAG", s, {y: [(r["parcalar"][y][j]["belge"][:8], r["parcalar"][y][j]["madde"], round(m[i][j], 2)) for j in np.argsort(-np.array(m[i]))[:3]] for y, m in r["benzerlik"].items()})
