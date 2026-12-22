# -*- coding: utf-8 -*-
"""sunumlar/_uretici/h08-gomme-deneme.ipynb üreticisi: hangi gömme modeli SDÜ yönetmeliklerinde doğru maddeyi buluyor?

Hoca kendi makinesinde çalıştırır (Ollama; Bilge için isteğe bağlı sentence-transformers).
Kullanım (proje kökünden):  python3 sunumlar/_uretici/h08_deneme_uret.py
"""
import json
from pathlib import Path

KOK = Path(__file__).resolve().parent.parent.parent


class Defter:
    def __init__(self):
        self.h = []

    def md(self, t):
        self.h.append({"cell_type": "markdown", "metadata": {}, "source": t.strip("\n").splitlines(keepends=True)})

    def kod(self, t):
        self.h.append({"cell_type": "code", "metadata": {}, "execution_count": None, "outputs": [],
                       "source": t.strip("\n").splitlines(keepends=True)})

    def yaz(self, yol):
        nb = {"cells": self.h, "metadata": {"kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
                                             "language_info": {"name": "python", "version": "3.11"}},
              "nbformat": 4, "nbformat_minor": 5}
        Path(yol).parent.mkdir(parents=True, exist_ok=True)
        Path(yol).write_text(json.dumps(nb, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        print(f"✔ {yol} ({len(self.h)} hücre)")


KURULUM = r'''
import json, math, os, re, time, urllib.request, urllib.error
from pathlib import Path

ADRES = "http://localhost:11434/api/embed"
KLASOR = next(p for p in (Path("."), Path("../../hafta-08")) if (p / "sorular.json").exists())
BELGE_KLASORU = KLASOR / "belgeler"

def ollama_gom(metinler, model, kes=True):
    """Metin listesini vektör listesine çevirir. Döner: (vektörler, okunan token sayısı)."""
    vektorler, okunan = [], 0
    for i in range(0, len(metinler), 16):                      # 16'şarlık paketler
        govde = {"model": model, "input": metinler[i:i + 16], "truncate": kes}
        istek = urllib.request.Request(ADRES, data=json.dumps(govde).encode("utf-8"), headers={"Content-Type": "application/json"})
        try:
            with urllib.request.urlopen(istek, timeout=900) as c:
                d = json.loads(c.read().decode("utf-8"))
        except urllib.error.HTTPError as h:
            raise RuntimeError(f"Ollama hata verdi ({h.code}): {h.read().decode('utf-8', 'ignore')[:300]}") from None
        except urllib.error.URLError:
            raise RuntimeError("Ollama'ya bağlanılamadı. Ollama çalışıyor mu? (`ollama list` deneyin)") from None
        vektorler += d["embeddings"]; okunan += d.get("prompt_eval_count", 0)
    return vektorler, okunan

def birim(v):
    n = math.sqrt(sum(x * x for x in v)) or 1.0
    return [x / n for x in v]

def benzerlik(a, b):                                           # iki birim vektörün iç çarpımı = kosinüs benzerliği
    return sum(x * y for x, y in zip(a, b))

BELGELER = {p.name: p.read_text(encoding="utf-8") for p in sorted(BELGE_KLASORU.glob("*.txt"))}
SORULAR = json.loads((KLASOR / "sorular.json").read_text(encoding="utf-8"))["sorular"]
for ad, m in BELGELER.items(): print(f"{ad:32} {len(m):6} karakter")
print(len(SORULAR), "soru")
'''

PARCALA = r'''
def sabit_parcala(boyut, ortusme=0):
    """Her belgeyi 'boyut' karakterlik parçalara böler; cümleye, maddeye bakmaz."""
    p = []
    for ad, m in BELGELER.items():
        i = 0
        while i < len(m):
            p.append({"belge": ad, "bas": i, "son": min(i + boyut, len(m)), "metin": m[i:i + boyut]})
            i += boyut - ortusme
    return p

MADDE_BASI = re.compile(r"(?m)^(?:[^\n]{1,110}\n\n)?(?:GEÇİCİ |EK )?MADDE\s*\d+")     # varsa başlığıyla birlikte

def madde_parcala(en_cok=1500):
    """Her maddeyi bir parça yapar; 'en_cok' karakteri aşan maddeyi fıkra sınırlarından böler."""
    p = []
    for ad, m in BELGELER.items():
        sinir = [x.start() for x in MADDE_BASI.finditer(m)]
        sinir = [0] + [s for s in sinir if s > 0] + [len(m)]
        for a, b in zip(sinir, sinir[1:]):
            if b - a <= en_cok:
                p.append({"belge": ad, "bas": a, "son": b, "metin": m[a:b]}); continue
            bas = a
            for k in [x.start() + a for x in re.finditer(r"\n\n", m[a:b])] + [b]:
                if k - bas > en_cok or k == b:
                    kesim = k if k == b else son_bosluk if son_bosluk > bas else k
                    p.append({"belge": ad, "bas": bas, "son": kesim, "metin": m[bas:kesim]}); bas = kesim
                    if k == b and bas < b: p.append({"belge": ad, "bas": bas, "son": b, "metin": m[bas:b]})
                son_bosluk = k
    return [x for x in p if x["metin"].strip()]

PARCALAMALAR = {"sabit 1000 karakter": sabit_parcala(1000), "madde madde": madde_parcala()}
for ad, p in PARCALAMALAR.items():
    u = sorted(len(x["metin"]) for x in p)
    print(f"{ad:22} {len(p):4} parça · en kısa {u[0]} · ortanca {u[len(u)//2]} · en uzun {u[-1]} karakter")

# Her sorunun doğru parçası: alıntının başladığı yeri içeren parça
for s in SORULAR: s["konum"] = BELGELER[s["belge"]].index(s["alinti"])
def dogru_mu(parca, s): return parca["belge"] == s["belge"] and parca["bas"] <= s["konum"] < parca["son"]
for ad, p in PARCALAMALAR.items():
    assert all(sum(dogru_mu(x, s) for x in p) >= 1 for s in SORULAR), ad
print("Her sorunun doğru parçası her iki parçalamada da var.")
'''

OLC = r'''
SONUCLAR = []          # her satır: bir model × bir parçalama

def olc(ad, gom_belge, gom_sorgu):
    """gom_belge / gom_sorgu: metin listesi alır, vektör listesi döner."""
    for p_ad, parcalar in PARCALAMALAR.items():
        t0 = time.time()
        pv = [birim(v) for v in gom_belge([x["metin"] for x in parcalar])]
        sv = [birim(v) for v in gom_sorgu([s["soru"] for s in SORULAR])]
        sure = time.time() - t0
        siralar = []
        for s, q in zip(SORULAR, sv):
            sirali = sorted(range(len(parcalar)), key=lambda i: -benzerlik(q, pv[i]))
            siralar.append(next(k for k, i in enumerate(sirali, 1) if dogru_mu(parcalar[i], s)))
        SONUCLAR.append({"model": ad, "parcalama": p_ad, "boyut": len(pv[0]), "sure": sure, "siralar": siralar,
                         "ilk1": sum(r == 1 for r in siralar), "ilk3": sum(r <= 3 for r in siralar),
                         "mrr": sum(1 / r for r in siralar) / len(siralar)})
        x = SONUCLAR[-1]
        print(f"{ad:34} {p_ad:20} ilk 1: {x['ilk1']:2}/{len(SORULAR)} · ilk 3: {x['ilk3']:2}/{len(SORULAR)} · MRR {x['mrr']:.2f} · {x['boyut']} boyut · {sure:5.1f} sn")
'''

OLLAMA = r'''
import zlib
def uclu_vektor(metinler, boyut=1024):
    """Anlam bilmeyen taban: metindeki harf üçlülerini sayar. Hiçbir model kullanmaz."""
    cikti = []
    for t in metinler:
        v = [0.0] * boyut; t = t.lower()
        for i in range(len(t) - 2): v[zlib.crc32(t[i:i + 3].encode("utf-8")) % boyut] += 1.0
        cikti.append(v)
    return cikti
olc("taban: harf üçlüleri (model yok)", uclu_vektor, uclu_vektor)

OLLAMA_MODELLERI = os.environ.get("DERS_GOMME", "embeddinggemma-2:270m,embeddinggemma-2:570m,bge-m3").split(",")

# EmbeddingGemma'nın İLK sürümünün belgelenmiş önekleri. İkinci sürüm için doğrulanmadı;
# Ollama'nın bunları kendisi ekleyip eklemediği de bilinmiyor. O yüzden iki türlü ölçüyoruz.
EG_SORGU, EG_BELGE = "task: search result | query: ", "title: none | text: "

CALISAN = []
for model in OLLAMA_MODELLERI:
    try:
        olc(model, lambda m, model=model: ollama_gom(m, model)[0], lambda m, model=model: ollama_gom(m, model)[0])
        CALISAN.append(model)
    except RuntimeError as h:
        print(f"✕ {model}: {h}\n   İndirmek için:  ollama pull {model}")
        continue
    if model.startswith("embeddinggemma"):
        olc(model + " + önek", lambda m, model=model: ollama_gom([EG_BELGE + x for x in m], model)[0],
                               lambda m, model=model: ollama_gom([EG_SORGU + x for x in m], model)[0])
'''

BAGLAM = r'''
# Model bir seferde ne kadar metin okuyabiliyor? Tek parça olarak bütün belgeyi veriyoruz.
# "truncate": False → sığmazsa Ollama sessizce kırpmak yerine hata verir.
for model in CALISAN:
    for ad, m in BELGELER.items():
        try:
            _, okunan = ollama_gom([m], model, kes=False)
            print(f"{model:26} {ad:32} {len(m):6} karakter → {okunan:6} token okundu")
        except RuntimeError as h:
            _, okunan = ollama_gom([m], model, kes=True)
            print(f"{model:26} {ad:32} {len(m):6} karakter → SIĞMADI; kırpılınca {okunan} token okundu  ({str(h)[:90]})")
'''

BILGE = r'''
# İsteğe bağlı: BİLGEM Bilge-embedding-1B (resmî yol: sentence-transformers). Çalıştırmak için:
#   1) huggingface.co/BILGEM-AI/Bilge-embedding-1B sayfasında koşulları kabul edin, `hf auth login` yapın
#   2) pip install "torch>=2.5.0" "transformers>=4.57.1" "sentence-transformers>=5.0.0"
#   3) not defterini DERS_BILGE=1 ortam değişkeniyle çalıştırın (2,5 GB indirir)
# trust_remote_code=True, modelin deposundaki Python kodunu bu makinede çalıştırır; model kartı bunu şart koşuyor.
if os.environ.get("DERS_BILGE") == "1":
    try:
        import torch
        from sentence_transformers import SentenceTransformer
        try:
            bilge = SentenceTransformer("BILGEM-AI/Bilge-embedding-1B", trust_remote_code=True, model_kwargs={"dtype": torch.bfloat16})
        except Exception as h:
            print("bfloat16 ile yüklenemedi, float32 deneniyor:", str(h)[:120])
            bilge = SentenceTransformer("BILGEM-AI/Bilge-embedding-1B", trust_remote_code=True)
        import transformers, sentence_transformers
        print("Bilge yüklendi · cihaz:", bilge.device, "· transformers", transformers.__version__, "· sentence-transformers", sentence_transformers.__version__, "· torch", torch.__version__)
        olc("Bilge-embedding-1B (resmî)", lambda m: [list(map(float, v)) for v in bilge.encode_document(m, batch_size=4)],
                                          lambda m: [list(map(float, v)) for v in bilge.encode_query(m, batch_size=4)])
    except Exception as h:
        print("✕ Bilge çalışmadı:", type(h).__name__, str(h)[:400])
else:
    print("Bilge atlandı (DERS_BILGE=1 verilmedi).")
'''

OZET = r'''
N = len(SORULAR)

def wilson(k, n, z=1.96):
    "Oranın %95 güven aralığı (Wilson)."
    if n == 0: return 0, 0
    p = k / n; pay = p + z * z / (2 * n); yay = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)); payda = 1 + z * z / n
    return (pay - yay) / payda, (pay + yay) / payda

def isaret_testi(a, b):
    "İki modelin ayrıştığı sorularda 'yarı yarıya' varsayımı altında bu kadar dengesizliğin olasılığı (iki yönlü)."
    n = a + b
    if n == 0: return 1.0
    return min(1.0, 2 * sum(math.comb(n, k) for k in range(0, min(a, b) + 1)) / 2 ** n)

satirlar = ["# Hafta 8 — gömme modeli denemesi", "", f"Tarih: {time.strftime('%d.%m.%Y %H:%M')} · {N} soru · {len(BELGELER)} belge", "",
            "| Model | Parçalama | İlk 1 | İlk 3 | İlk 3 (%95 aralık) | MRR | Boyut | Süre (sn) |", "|---|---|---|---|---|---|---|---|"]
for x in sorted(SONUCLAR, key=lambda x: (-x["ilk3"], -x["mrr"])):
    a, b = wilson(x["ilk3"], N)
    satirlar.append(f"| {x['model']} | {x['parcalama']} | {x['ilk1']}/{N} | {x['ilk3']}/{N} | %{100*a:.0f}–%{100*b:.0f} | {x['mrr']:.2f} | {x['boyut']} | {x['sure']:.1f} |")
print("\n".join(satirlar[4:]))

# Modelleri ikişer ikişer karşılaştır: aynı sorularda biri ilk 3'e sokup diğeri sokamadı mı?
secili = [x for x in SONUCLAR if x["parcalama"] == "madde madde"]
satirlar += ["", "## Eşli karşılaştırma (madde madde, ilk 3)", "", "| A | B | yalnız A buldu | yalnız B buldu | p (işaret testi) |", "|---|---|---|---|---|"]
for i, A in enumerate(secili):
    for B in secili[i + 1:]:
        ya = sum(a <= 3 < b for a, b in zip(A["siralar"], B["siralar"])); yb = sum(b <= 3 < a for a, b in zip(A["siralar"], B["siralar"]))
        satirlar.append(f"| {A['model']} | {B['model']} | {ya} | {yb} | {isaret_testi(ya, yb):.3f} |")
print("\n" + "\n".join(satirlar[satirlar.index('## Eşli karşılaştırma (madde madde, ilk 3)'):]))

# Soru türüne göre (madde madde, ilk 3)
turler = sorted({s["tur"] for s in SORULAR})
satirlar += ["", "## Soru türüne göre (madde madde, ilk 3)", "", "| Model | " + " | ".join(turler) + " |", "|---|" + "---|" * len(turler)]
for x in secili:
    h = []
    for t in turler:
        idx = [k for k, s in enumerate(SORULAR) if s["tur"] == t]
        h.append(f"{sum(x['siralar'][k] <= 3 for k in idx)}/{len(idx)}")
    satirlar.append(f"| {x['model']} | " + " | ".join(h) + " |")
print("\n" + "\n".join(satirlar[satirlar.index('## Soru türüne göre (madde madde, ilk 3)'):]))

# İlk 12 soru (ilk denemenin çekirdek seti) ile geri kalanı ayrı ayrı
C = json.loads((KLASOR / "sorular.json").read_text(encoding="utf-8")).get("cekirdek", 12)
satirlar += ["", "## Çekirdek 12 soru / yeni sorular (madde madde, ilk 3)", ""]
for x in secili:
    satirlar.append(f"- {x['model']}: çekirdek {sum(r <= 3 for r in x['siralar'][:C])}/{C} · yeni {sum(r <= 3 for r in x['siralar'][C:])}/{N - C}")
print("\n" + "\n".join(satirlar[-len(secili) - 2:]))

# Kaçan sorular: en az bir modelin ilk 3'e sokamadığı sorular
satirlar += ["", "## En az bir modelin kaçırdığı sorular (madde madde)", "", "Sütunlar: " + " | ".join(f"{i+1}={x['model']}" for i, x in enumerate(secili)), "", "```"]
for k, s in enumerate(SORULAR):
    if any(x["siralar"][k] > 3 for x in secili):
        satirlar.append(" ".join(f"{x['siralar'][k]:3}" for x in secili) + f"  {s['belge'][:6]} {s['madde']:15} {s['soru'][:70]} [{s['tur']}]")
satirlar += ["```", "", "Bütün sıralar: " + json.dumps({x["model"] + " / " + x["parcalama"]: x["siralar"] for x in SONUCLAR}, ensure_ascii=False)]
print("\n" + "\n".join(satirlar[satirlar.index('## En az bir modelin kaçırdığı sorular (madde madde)'):-2]))
Path("gomme-sonuc.md").write_text("\n".join(satirlar) + "\n", encoding="utf-8")
print("\n✔ gomme-sonuc.md yazıldı")
'''


def deneme():
    d = Defter()
    d.md("""
# Hafta 8 hazırlığı — hangi gömme modeli?

Bu defter **öğrenci lab'ı değil**, hocanın karar denemesi. Üç SDÜ yönetmeliğini parçalara böler, her parçayı ve
**100 soruyu** aynı modelle vektöre çevirir ve şunu sayar: **sorunun cevabını içeren parça ilk 3'e girdi mi?**

Model çağrısı yok, yalnızca gömme; birkaç dakikada biter. Önce modelleri indirin:

```
ollama pull embeddinggemma-2:270m
ollama pull embeddinggemma-2:570m
ollama pull bge-m3
```

Çalıştırmak için (`sunumlar/_uretici` klasöründe):

```
jupyter nbconvert --to notebook --execute h08-gomme-deneme.ipynb --output h08-gomme-deneme-cikti.ipynb --ExecutePreprocessor.timeout=3600
```
""")
    d.kod(KURULUM)
    d.md("## 1 · Parçalama\nİki yol: maddeye bakmadan 1000 karakterlik dilimler ve her maddeyi bütün tutan bölme.")
    d.kod(PARCALA)
    d.md("## 2 · Ölçüm\n**İlk 3:** doğru parça ilk üç sonuç arasında. **MRR:** doğru parçanın sırasının tersinin ortalaması (1,00 = hep birinci).")
    d.kod(OLC)
    d.kod(OLLAMA)
    d.md("## 3 · Model ne kadar metin okuyabiliyor?\nOllama sayfası EmbeddingGemma 2 için bir yerde 8K, bir yerde 256K diyor. Ölçüyoruz.")
    d.kod(BAGLAM)
    d.md("## 4 · Bilge-embedding-1B (isteğe bağlı)")
    d.kod(BILGE)
    d.md("## 5 · Sonuç\nGüven aralığı ve eşli karşılaştırma: iki model aynı 100 soruda sınandığı için, yalnızca **ayrıştıkları** sorulara bakılır. `p` küçükse (kabaca 0,05 altı) fark şansla açıklanamayacak kadar tek yönlüdür.")
    d.kod(OZET)
    d.yaz(KOK / "sunumlar" / "_uretici" / "h08-gomme-deneme.ipynb")


if __name__ == "__main__":
    deneme()
