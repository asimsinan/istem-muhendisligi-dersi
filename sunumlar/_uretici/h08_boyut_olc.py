# -*- coding: utf-8 -*-
"""Parça boyutu ölçümü, iki adım. Hocanın makinesinde (Ollama açık, bge-m3 inmiş) çalışır; ek paket istemez.

  cd hafta-08
  python3 ../sunumlar/_uretici/h08_boyut_olc.py ara                                → 1. adım: yalnızca arama (boyut-arama.json)
  python3 ../sunumlar/_uretici/h08_boyut_olc.py ortusme                            → 1b: 5 boyut × 5 örtüşme oranı, yalnızca arama (boyut-ortusme.json)
  python3 ../sunumlar/_uretici/h08_boyut_olc.py cevap qwen3.5:9b madde-1500 5      → 2. adım: 100 cevap + belgede olmayan 10 soru
                                                                                    (cevap-boyut-<model>-<ayar>-k<parça>.json; yarıda kesilirse sürer)
İki isabet ölçüsü var:
  tek    : alıntının TAMAMI tek bir parçada (demo ve lab'daki ölçü)
  birlik : alıntı, gelen parçaların BİRLEŞİMİNDE tam (kural ikiye bölünmüş ama iki yarısı da gelmiş olabilir)
"""
import json, math, sys, time
from operator import mul
from pathlib import Path

if len(sys.argv) < 2 or sys.argv[1] not in ("ara", "ortusme", "cevap") or (sys.argv[1] == "cevap" and len(sys.argv) != 5):
    sys.exit(__doc__)
ARG = sys.argv[1:]
sys.argv = [sys.argv[0]] + ([ARG[1]] if ARG[0] == "cevap" else [])
sys.path.insert(0, str(Path(__file__).resolve().parent))
import h08_cevap_olc as C                                # lab ile AYNI parçalama, gömme, istem; çalışma klasörünü hafta-08 yapar

BOYUTLAR = (400, 800, 1200, 1600, 2400)
AYARLAR = {f"sabit-{b}{'-o15' if o else ''}": (lambda b=b, o=o: C.sabit_parcala(b, o)) for b in BOYUTLAR for o in (0, .15)}
AYARLAR.update({f"madde-{n}": (lambda n=n: C.madde_parcala(n)) for n in (800, 1500, 2400)})
ORANLAR = (0, 10, 20, 30, 50)
ORTUSME = {f"sabit-{b}{f'-o{o}' if o else ''}": (lambda b=b, o=o: C.sabit_parcala(b, o / 100)) for b in BOYUTLAR for o in ORANLAR}
BUTCELER = (2400, 4800, 9600)


def birim(v):
    u = math.sqrt(sum(x * x for x in v))
    return [x / u for x in v]


def sirala(pv, sv):
    puan = [sum(map(mul, sv, p)) for p in pv]
    return sorted(range(len(pv)), key=lambda i: -puan[i])


def kapsar(parcalar, s):
    """Alıntı, bu parçaların birleşiminde baştan sona var mı?"""
    yer = s["bas"]
    for a, b in sorted((p["bas"], p["son"]) for p in parcalar if p["belge"] == s["belge"]):
        if a <= yer < b:
            yer = b
    return yer >= s["son"]


def ara_olc(ayarlar, dosya):
    sv = [birim(v) for v in C.SORU_V]
    sonuc = {}
    for ad, kur in ayarlar.items():
        t0 = time.perf_counter()
        ps = kur(); pv = [birim(v) for v in C.gom([p["metin"] for p in ps])]
        satir = []
        for s, v in zip(C.SORULAR, sv):
            sira = [ps[i] for i in sirala(pv, v)]
            tek = next((k for k, p in enumerate(sira, 1) if C.dogru_parca(p, s)), None)
            birlik = next((k for k in range(1, len(sira) + 1) if kapsar(sira[:k], s)), None)
            top, uz = 0, []
            for p in sira[:40]:
                top += len(p["metin"]); uz.append(top)
            satir.append({"tek": tek, "birlik": birlik, "uzunluk": uz})
        sonuc[ad] = {"parca": len(ps), "kesilen": sum(x["tek"] is None for x in satir), "sorular": satir}
        print(f"  {ad:16} {len(ps):4} parça · {time.perf_counter() - t0:.0f} sn", flush=True)
    Path(dosya).write_text(json.dumps(sonuc), encoding="utf-8")
    tablo(sonuc)
    print("\n✔", dosya)


def tablo(sonuc):
    def ilk(x, olcu, k): return sum(s[olcu] is not None and s[olcu] <= k for s in x["sorular"])
    def butce(x, olcu, b): return sum(s[olcu] is not None and s[olcu] <= len(s["uzunluk"]) and s["uzunluk"][s[olcu] - 1] <= b for s in x["sorular"])
    for olcu, acik in (("tek", "alıntının tamamı TEK parçada"), ("birlik", "alıntı gelen parçaların BİRLEŞİMİNDE")):
        print(f"\n{acik} (100 soruda)")
        print(f'{"ayar":16} {"parça":>5} {"kesilen":>7} |{"ilk1":>5}{"ilk3":>5}{"ilk5":>5}{"ilk10":>6} |' + "".join(f"{b:>6}" for b in BUTCELER) + "  karakterlik bütçeyle")
        for ad, x in sonuc.items():
            print(f'{ad:16} {x["parca"]:5} {x["kesilen"]:7} |' + "".join(f"{ilk(x, olcu, k):{g}}" for k, g in ((1, 5), (3, 5), (5, 5), (10, 6))) + " |" + "".join(f"{butce(x, olcu, b):6}" for b in BUTCELER))


def cevap_olc(model, ayar, kac):
    hepsi = {**ORTUSME, **AYARLAR}
    if ayar not in hepsi:
        sys.exit("Ayarlar: " + ", ".join(hepsi))
    ps = hepsi[ayar](); pv = [birim(v) for v in C.gom([p["metin"] for p in ps])]
    sv = [birim(v) for v in C.SORU_V]; yv = [birim(v) for v in C.gom(C.YOK)]
    dosya = Path(f'cevap-boyut-{model.replace(":", "-").replace("/", "-")}-{ayar}-k{kac}.json')
    kayit = json.loads(dosya.read_text(encoding="utf-8")) if dosya.exists() else {"model": model, "ayar": ayar, "k": kac, "cevaplar": {}}
    isler = [("rag", i, s["soru"], sv[i]) for i, s in enumerate(C.SORULAR)] + [("yok", i, q, yv[i]) for i, q in enumerate(C.YOK)]
    t0 = time.perf_counter(); yapilan = 0
    for n, (tur, i, soru, v) in enumerate(isler, 1):
        a = f"{tur}/{i}"
        if a in kayit["cevaplar"]:
            continue
        b = [ps[j] for j in sirala(pv, v)[:kac]]
        c = C.sor(C.istem_kur(soru, b))
        if c["okunan"] > 7800:
            sys.exit(f"İstem {c['okunan']} token: 8.192'lik pencereye sığmıyor olabilir. Daha az parçayla deneyin.")
        ek = {} if tur == "yok" else {"dogru_no": [k for k, p in enumerate(b, 1) if C.dogru_parca(p, C.SORULAR[i])], "birlik": kapsar(b, C.SORULAR[i])}
        kayit["cevaplar"][a] = {"cevap": c["cevap"], "okunan": c["okunan"], "saniye": round(c["saniye"], 2), "parcalar": [f'{p["belge"].split("-")[0]} {p["madde"]}' for p in b], **ek}
        yapilan += 1
        if yapilan % 10 == 0 or n == len(isler):
            dosya.write_text(json.dumps(kayit, ensure_ascii=False, indent=1), encoding="utf-8")
            gecen = time.perf_counter() - t0
            print(f"  {n}/{len(isler)} · {gecen / 60:.1f} dk geçti, yaklaşık {gecen / yapilan * (len(isler) - n) / 60:.0f} dk kaldı", flush=True)
    print("✔", dosya.name)


if __name__ == "__main__":
    if ARG[0] == "cevap":
        cevap_olc(ARG[1], ARG[2], int(ARG[3]))
    else:
        ara_olc(*((AYARLAR, "boyut-arama.json") if ARG[0] == "ara" else (ORTUSME, "boyut-ortusme.json")))
