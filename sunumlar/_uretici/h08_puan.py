"""Elle okunarak verilen puanları özetler ve modelleri soru soru karşılaştırır.
Kullanım: python3 h08_puan.py <puan.json> <cevap.json> [<puan2.json> <cevap2.json>]
Puan dosyası: her koşul için yalnız "dogru" ve "yarim" soru numaraları (gerisi yanlış)."""
import json, re, sys
K = [("belgesiz", "Belgesiz"), ("elden", "Doğru madde elden"), ("rag-madde", "RAG madde madde"), ("rag-2400", "RAG 2400")]
def yukle(p, c):
    P = json.load(open(p)); C = json.load(open(c))["cevaplar"]
    for k, _ in K:
        assert not set(P[k]["dogru"]) & set(P[k]["yarim"]), (p, k)
        assert all(0 <= i < 100 for i in P[k]["dogru"] + P[k]["yarim"])
    return P, C
def ozet(ad, P, C):
    print("==", ad)
    for k, t in K:
        d, y = P[k]["dogru"], P[k]["yarim"]
        print(f"{t:18} doğru {len(d):3} · yarım {len(y):3} · yanlış {100-len(d)-len(y):3}")
        if k.startswith("rag"):
            var = [i for i in range(100) if C[f"{k}/{i}"]["dogru_no"]]
            no = sum(bool({int(n) for n in re.findall(r"\[(\d+)\]", C[f"{k}/{i}"]["cevap"])} & set(C[f"{k}/{i}"]["dogru_no"])) for i in var)
            print(f"   doğru parça geldi {len(var)} → doğru {len(set(var)&set(d))}, yarım {len(set(var)&set(y))}; gelmedi {100-len(var)} → doğru {len(set(d)-set(var))}; kaynak no doğru {no}/{len(var)}")
    print("Belgede olmayan 10 soruda uydurma:", len(P["yok_uydurma"]))
a = [yukle(sys.argv[i], sys.argv[i+1]) for i in range(1, len(sys.argv), 2)]
for i, (P, C) in enumerate(a): ozet(sys.argv[1+2*i].split("/")[-1], P, C)
if len(a) == 2:
    for k, t in K:
        x, y = (set(p[k]["dogru"]) for p, _ in a)
        print(f"{t}: yalnız 1. doğru {len(x-y)}, yalnız 2. doğru {len(y-x)}")
