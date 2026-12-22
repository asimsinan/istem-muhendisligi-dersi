# -*- coding: utf-8 -*-
"""hafta-08/demo.ipynb (hoca) ve hafta-08/lab.ipynb (öğrenci) üreticisi.

Kendi bilgisayarında çalışır: Ollama (bge-m3 + qwen3.5:2b) ve Chroma. Belgeler: hafta-08/belgeler/*.txt
Kullanım (proje kökünden):  python3 sunumlar/_uretici/h08_nb_uret.py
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
        Path(yol).write_text(json.dumps(nb, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        print(f"✔ {yol} ({len(self.h)} hücre)")


KURULUM = r'''
import json, math, os, re, time, urllib.request, urllib.error
from datetime import date
from pathlib import Path

GOMME = os.environ.get("DERS_GOMME", "bge-m3")          # metni vektöre çeviren model
MODEL = os.environ.get("DERS_MODEL", "qwen3.5:2b")      # cevabı yazan model
OLLAMA = "http://localhost:11434"


def istek(yol, govde):
    r = urllib.request.Request(OLLAMA + yol, data=json.dumps(govde).encode("utf-8"), headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(r, timeout=900) as c:
            return json.loads(c.read().decode("utf-8"))
    except urllib.error.HTTPError as h:
        raise RuntimeError(f"Ollama hata verdi ({h.code}): {h.read().decode('utf-8', 'ignore')[:200]}") from None
    except urllib.error.URLError:
        raise RuntimeError("Ollama'ya bağlanılamadı. Ollama çalışıyor mu? (`ollama list` deneyin)") from None


def gom(metinler, model=None):
    """Metin listesi → vektör listesi. truncate=False: sığmayan metin sessizce kırpılmaz, hata verir."""
    v = []
    for i in range(0, len(metinler), 16):
        v += istek("/api/embed", {"model": model or GOMME, "input": metinler[i:i + 16], "truncate": False})["embeddings"]
    return v


def sor(mesajlar):
    """Cevap modeline tek istek. Döner: cevap, okunan (girdi token'ı), saniye."""
    t0 = time.perf_counter()
    govde = {"model": MODEL, "messages": mesajlar, "stream": False, "think": False,
             "options": {"temperature": 0, "num_predict": 300, "num_ctx": 8192}}
    try:
        d = istek("/api/chat", govde)
    except RuntimeError as h:
        if "(400)" not in str(h):
            raise
        govde.pop("think"); d = istek("/api/chat", govde)      # bu model "think" ayarını tanımıyor
    return {"cevap": d["message"]["content"].strip(), "okunan": d.get("prompt_eval_count", 0), "saniye": time.perf_counter() - t0}


def benzerlik(a, b):
    """Kosinüs benzerliği: 1'e yakınsa aynı yöne bakıyorlar (anlamca yakın)."""
    return sum(x * y for x, y in zip(a, b)) / (math.sqrt(sum(x * x for x in a)) * math.sqrt(sum(y * y for y in b)))
'''

BELGE = r'''
BELGELER = {p.name: p.read_text(encoding="utf-8") for p in sorted(Path("belgeler").glob("*.txt"))}
SORU_DOSYASI = json.loads(Path("sorular.json").read_text(encoding="utf-8"))
SORULAR = SORU_DOSYASI["sorular"]                        # 100 soru: her birinin cevabı, maddesi ve metindeki alıntısı belli
CEKIRDEK = SORULAR[:SORU_DOSYASI["cekirdek"]]            # ilk 12: cevap ölçümünde kullanılır
for ad, m in BELGELER.items():
    print(f"{ad:32} {len(m):6} karakter")
print(len(SORULAR), "soru,", len(CEKIRDEK), "tanesi çekirdek")
'''

PARCALA = r'''
MADDE = re.compile(r"(?m)^(?:[^\n]{1,110}\n\n)?(GEÇİCİ )?MADDE\s*(\d+)")      # varsa bir üst satırdaki başlığıyla birlikte


def hangi_madde(m, bas, son):
    """Parçanın içinden geçtiği maddeler: kaynak gösterirken kullanacağız (metadata)."""
    hepsi = [(x.start(), ("Geçici " if x[1] else "") + "Madde " + x[2]) for x in MADDE.finditer(m)]
    onceki = [ad for yer, ad in hepsi if yer <= bas][-1:]
    icinde = [ad for yer, ad in hepsi if bas < yer < son]
    adlar = onceki + icinde
    return "giriş" if not adlar else adlar[0] if len(adlar) == 1 else f"{adlar[0]} – {adlar[-1]}"


def parca(ad, m, bas, son):
    return {"belge": ad, "bas": bas, "son": son, "madde": hangi_madde(m, bas, son), "metin": m[bas:son]}


def sabit_parcala(boyut, ortusme=0.0):
    """Metni 'boyut' karakterlik dilimlere böler; cümleye, maddeye bakmaz. ortusme=0.15 → komşu dilimler %15 üst üste biner."""
    p, adim = [], int(boyut * (1 - ortusme))
    for ad, m in BELGELER.items():
        bas = 0
        while True:
            son = min(bas + boyut, len(m))
            p.append(parca(ad, m, bas, son))
            if son == len(m):
                break
            bas += adim
    return p


def madde_parcala(en_cok=800):
    """Yapıya duyarlı: her madde (başlığıyla) bir parça; en_cok karakteri aşan madde fıkra sınırından bölünür."""
    p = []
    for ad, m in BELGELER.items():
        baslar = [x.start() for x in MADDE.finditer(m)]
        for a, b in zip([0] + baslar, baslar + [len(m)]):
            sinirlar = [a + x.end() for x in re.finditer(r"\n\n", m[a:b])] + [b]
            bas = a
            for simdi, sonraki in zip(sinirlar, sinirlar[1:] + [None]):
                if sonraki is None or sonraki - bas > en_cok:
                    if m[bas:simdi].strip():
                        p.append(parca(ad, m, bas, simdi))
                    bas = simdi
    return p
'''

DEPO = r'''
try:
    import chromadb
    from chromadb.config import Settings
    istemci = chromadb.EphemeralClient(Settings(anonymized_telemetry=False))     # yalnızca bellekte; defter kapanınca silinir
    print("Chroma", chromadb.__version__)
except ImportError:
    istemci = None
    print("Chroma kurulu değil: aynı arama saf Python'la yapılacak. Ölçüm sonuçları değişmez.")


def depo_kur(ad, parcalar):
    """Parçaları gömer ve saklar."""
    v = gom([p["metin"] for p in parcalar])
    if istemci is None:
        return {"parcalar": parcalar, "v": v}
    if ad in [k.name for k in istemci.list_collections()]:
        istemci.delete_collection(ad)
    k = istemci.create_collection(ad, embedding_function=None, configuration={"hnsw": {"space": "cosine"}})
    k.add(ids=[str(i) for i in range(len(parcalar))], embeddings=v, documents=[p["metin"] for p in parcalar],
          metadatas=[{"belge": p["belge"], "madde": p["madde"]} for p in parcalar])
    return {"parcalar": parcalar, "k": k}


def ara(depo, soru_v, kac=3):
    """Soruya en yakın 'kac' parça, yakından uzağa. Her parçaya 'benzerlik' eklenir."""
    kac = min(kac, len(depo["parcalar"]))
    if "k" in depo:
        r = depo["k"].query(query_embeddings=[soru_v], n_results=kac)
        sira = [(int(i), 1 - u) for i, u in zip(r["ids"][0], r["distances"][0])]     # Chroma uzaklık verir: benzerlik = 1 − uzaklık
    else:
        sira = sorted(((i, benzerlik(soru_v, x)) for i, x in enumerate(depo["v"])), key=lambda t: -t[1])[:kac]
    return [{**depo["parcalar"][i], "benzerlik": b} for i, b in sira]
'''

CEVAP = r'''
SISTEM = """Sana bir soru ve numaralı belge parçaları verilecek.
- Yalnızca bu parçalardaki bilgiye dayan; başka bilgi ekleme.
- Cevap parçalarda yoksa yalnızca şunu yaz: Belgede bulamadım.
- Cevabı bir iki cümleyle ver ve dayandığın parçanın numarasını köşeli parantezle ekle, örneğin [2]."""


# Talimatı parçalardan SONRA yineliyoruz: 2B modelde doğru kaynak numarası 12 soruda 2'den 7'ye çıktı (Hafta 6: konum etkisi).
HATIRLAT = ('Yalnızca yukarıdaki parçalara dayanarak bir iki cümleyle cevap ver. Cevabın sonuna dayandığın parçanın numarasını yaz; '
            'biçim: "... [1]". Cevap parçalarda yoksa yalnızca "Belgede bulamadım." yaz.')


def istem_kur(soru, bulunan, hatirlat=True):
    blok = "\n\n".join(f'<parca no="{i}" belge="{p["belge"]}" madde="{p["madde"]}">\n{p["metin"].strip()}\n</parca>'
                       for i, p in enumerate(bulunan, 1))
    return [{"role": "system", "content": SISTEM}, {"role": "user", "content": f"{blok}\n\nSoru: {soru}" + (f"\n\n{HATIRLAT}" if hatirlat else "")}]


def rag(depo, soru, kac=3):
    """Hattın tamamı: soruyu göm → ara → istemi kur → cevap al → kaynağı çöz."""
    bulunan = ara(depo, gom([soru])[0], kac)
    c = sor(istem_kur(soru, bulunan))
    no = sorted({int(n) for n in re.findall(r"\[(\d+)\]", c["cevap"])})
    c["bulunan"] = bulunan
    c["kaynak"] = [f'{bulunan[n - 1]["belge"]}, {bulunan[n - 1]["madde"]}' if 1 <= n <= len(bulunan) else f"[{n}] diye bir parça yok!" for n in no]
    return c


def goster(soru, c):
    print("SORU  :", soru)
    for i, p in enumerate(c["bulunan"], 1):
        print(f'  [{i}] {p["benzerlik"]:.2f}  {p["belge"]}, {p["madde"]}')
    print("CEVAP :", c["cevap"])
    print("KAYNAK:", " | ".join(c["kaynak"]) or "(model kaynak göstermedi)", f'  · okunan {c["okunan"]} token, {c["saniye"]:.1f} sn\n')
'''

OLCUM = r'''
for s in SORULAR:                                        # alıntının belgedeki yeri
    s["bas"] = BELGELER[s["belge"]].index(s["alinti"]); s["son"] = s["bas"] + len(s["alinti"])


def dogru_parca(p, s):
    """Doğru parça = cevabı taşıyan alıntının TAMAMINI içeren parça."""
    return p["belge"] == s["belge"] and p["bas"] <= s["bas"] and s["son"] <= p["son"]


SORU_V = gom([s["soru"] for s in SORULAR])               # sorular bir kez gömülür, her ayarda yeniden kullanılır


def ayar_olc(ad, parcalar, butce=2400):
    """Bir parçalama ayarını 100 soruda ölçer. Cevap modeli çalışmaz; yalnızca arama ölçülür."""
    t0 = time.perf_counter()
    depo = depo_kur(re.sub(r"\W+", "-", ad.encode("ascii", "ignore").decode()).strip("-") + "-ayar", parcalar)
    kesilen = sum(not any(dogru_parca(p, s) for p in parcalar) for s in SORULAR)
    ilk3 = ayni = uzunluk = 0
    for s, v in zip(SORULAR, SORU_V):
        b = ara(depo, v, 12)
        ilk3 += any(dogru_parca(p, s) for p in b[:3])
        uzunluk += sum(len(p["metin"]) for p in b[:3])
        toplam = 0                                       # aynı bütçe: en yakından başla, bütçe dolana kadar al
        for p in b:
            if toplam + len(p["metin"]) > butce:
                break
            toplam += len(p["metin"])
            if dogru_parca(p, s):
                ayni += 1; break
    return {"ad": ad, "depo": depo, "parca": len(parcalar), "kesilen": kesilen, "ilk3": ilk3,
            "karakter": uzunluk // len(SORULAR), "ayni": ayni, "saniye": time.perf_counter() - t0}


def tablo(sonuclar):
    n = len(SORULAR)
    s = ["| Ayar | Parça sayısı | Kesilen alıntı | İlk 3'te | 3 parçanın uzunluğu | Aynı bütçeyle |", "|---|---|---|---|---|---|"]
    s += [f'| {x["ad"]} | {x["parca"]} | {x["kesilen"]} | {x["ilk3"]}/{n} | {x["karakter"]} karakter | {x["ayni"]}/{n} |' for x in sonuclar]
    return "\n".join(s)
'''

AYARLAR = r'''
AYARLAR = [("küçük (800)", sabit_parcala(800)),
           ("küçük + %15 örtüşme", sabit_parcala(800, 0.15)),
           ("büyük (2400)", sabit_parcala(2400)),
           ("büyük + %15 örtüşme", sabit_parcala(2400, 0.15)),
           ("madde madde", madde_parcala())]
SONUC = [ayar_olc(ad, p) for ad, p in AYARLAR]
print(tablo(SONUC))
print("\ntoplam", round(sum(x["saniye"] for x in SONUC)), "saniye")
'''

HAZIRLIK = """
```
ollama pull bge-m3          # gömme modeli, yaklaşık 1,2 GB
ollama pull qwen3.5:2b      # Hafta 5–6'dan duruyor olmalı

python3 -m venv .venv               # Windows: py -m venv .venv
source .venv/bin/activate           # Windows: .venv\\Scripts\\activate
pip install jupyter chromadb
```

Sanal ortam (`.venv`), Chroma'nın getirdiği paketlerin bilgisayarınızdaki başka projeleri bozmasını önler.
"""


# ═══════════════════════════════════════════════════════════ DEMO
def demo():
    d = Defter()
    d.md(f"""
# Hafta 8 · Demo defteri (hoca)

RAG hattının her adımı çalışan hâliyle. Bölüm numaraları slaytlardaki **demo H8·n** etiketleriyle aynıdır.
Colab'da değil, kendi bilgisayarınızda (`hafta-08` klasöründe) çalışır. Hazırlık:
{HAZIRLIK}
H8·3'ün ilk hücresi için ayrıca `ollama pull embeddinggemma-2:270m` (0,3 GB); yoksa hücre atlar.
""")
    d.kod(KURULUM); d.kod(BELGE)
    d.md("""
## H8·1 · Aynı soru: belgesiz ve belgeli

Model yönetmeliği hiç okumadı. İlk cevapta yalnızca soru var; ikincisinde ilgili fıkra da bağlamda. (Bazı sorularda model belgesiz de tutturabilir: “sınava ilk 10 dakika” gibi yaygın kurallar. Tutturması bildiğini göstermez.)
""")
    d.kod(r'''
for s in [SORULAR[2], SORULAR[0]]:
    m = BELGELER[s["belge"]]; i = m.index(s["alinti"])
    fikra = m[m.rfind("\n\n", 0, i) + 2: m.index("\n\n", i)]
    soru = "Süleyman Demirel Üniversitesi yönetmeliğine göre: " + s["soru"] + " Bir cümleyle cevapla."
    b = sor([{"role": "user", "content": soru}])["cevap"]
    v = sor([{"role": "user", "content": f"<yonetmelik>\n{fikra}\n</yonetmelik>\n\nYalnızca yukarıdaki metne dayan. {soru}"}])["cevap"]
    print(f'SORU    : {s["soru"]}\nBELGESİZ: {b}\nBELGELİ : {v}\nDOĞRUSU : {s["cevap"]}  ({s["madde"]})\n')
''')
    d.md("""
**Tahtaya:** Model değişmedi, soru değişmedi; değişen yalnızca bağlam. RAG, doğru fıkrayı bizim yerimize bulan düzenektir.

## H8·2 · Anlam mı, kelime mi?

Her üçlüde birinci cümle ikinciyle **aynı anlamda**, üçüncüyle **aynı kelimeyi** taşıyor. *harf*: iki cümlenin ne kadar aynı harflerle yazıldığı; *model*: gömme modelinin verdiği benzerlik.
""")
    d.kod(r'''
UCLULER = [("Okulu bıraktım.", "Üniversiteden ayrıldım.", "Anahtarı masaya bıraktım."),
           ("Harcımı yatırdım.", "Öğrenim ücretini ödedim.", "Çocuğu erken yatırdım."),
           ("Kaydımı dondurmak istiyorum.", "Okula bir dönem ara vermek istiyorum.", "Dondurma yemek istiyorum.")]

def uclu(a, b):
    """Ortak harf üçlüsü oranı: anlam bilmeyen ölçü."""
    k = lambda t: {t.lower()[i:i + 3] for i in range(len(t) - 2)}
    return len(k(a) & k(b)) / len(k(a) | k(b))

v = gom([UCLULER[0][0]])[0]
print(f"vektör uzunluğu: {len(v)} sayı · ilk beşi: {[round(x, 3) for x in v[:5]]}\n")
for a, b, c in UCLULER:
    va, vb, vc = gom([a, b, c])
    print(f"{a}\n   aynı anlam  : harf {uclu(a, b):.2f} · model {benzerlik(va, vb):.2f}   {b}\n   aynı kelime : harf {uclu(a, c):.2f} · model {benzerlik(va, vc):.2f}   {c}\n")
''')
    d.md("""
**Sorun:** Üçüncü üçlüde ne oldu? Model “dondurmak” kelimesine takıldı ve yanlış cümleyi daha yakın buldu. Anlam araması güçlüdür ama **kusursuz değildir**; bu yüzden ölçüyoruz. Sayının kendisine değil **sırasına** bakın: alakasız cümleler bile 0,5–0,7 alıyor.

## H8·3 · İki gömme tuzağı

**a) Önek.** Bazı modeller metnin başında bir görev etiketi bekler. Aynı model, aynı 100 soru; tek fark etiket.
""")
    d.kod(PARCALA)
    d.kod(r'''
def ilk3_say(model, belge_oneki="", soru_oneki=""):
    p = madde_parcala(); pv = gom([belge_oneki + x["metin"] for x in p], model); sv = gom([soru_oneki + s["soru"] for s in SORULAR], model)
    say = 0
    for s, q in zip(SORULAR, sv):
        yer = BELGELER[s["belge"]].index(s["alinti"])
        en_iyi = sorted(range(len(p)), key=lambda i: -benzerlik(q, pv[i]))[:3]
        say += any(p[i]["belge"] == s["belge"] and p[i]["bas"] <= yer < p[i]["son"] for i in en_iyi)
    return say

try:
    print("embeddinggemma-2, etiketsiz :", ilk3_say("embeddinggemma-2:270m"), "/ 100")
    print("embeddinggemma-2, etiketli  :", ilk3_say("embeddinggemma-2:270m", "title: none | text: ", "task: search result | query: "), "/ 100")
except RuntimeError as h:
    print("Atlandı:", h)
print("bge-m3 (etiket istemiyor)   :", ilk3_say("bge-m3"), "/ 100")
''')
    d.md("**b) Sessiz kırpma.** Bütün yönetmeliği tek parça olarak gömmeyi deneyelim: önce varsayılan ayarla, sonra `truncate: false` ile.")
    d.kod(r'''
m = BELGELER["lisans-yonetmeligi-2026.txt"]
r = istek("/api/embed", {"model": GOMME, "input": m})
print(f"{len(m)} karakterlik belge → {r.get('prompt_eval_count')} token okundu, vektör geldi, uyarı yok.")
yarim = istek("/api/embed", {"model": GOMME, "input": m[:len(m) // 2]})["embeddings"][0]
print("Belgenin tamamı ile yalnızca ilk yarısının vektörü arasındaki benzerlik:", round(benzerlik(r["embeddings"][0], yarim), 4))
try:
    gom([m])
except RuntimeError as h:
    print("truncate: false →", h)
''')
    d.md("""
Benzerlik 1,0 çıkıyorsa model iki metni **aynı** sanıyor demektir: ikinci yarıyı hiç okumadı. Hafta 6'daki sessiz kırpmanın gömme tarafı.

## H8·4 · Aynı madde, üç bölme

Madde 30'daki geç kalma kuralının çevresi: Kesim yerleri `▌` ile gösteriliyor.
""")
    d.kod(r'''
yer = m.index("Sınava geç kalan öğrenciler"); a, b = yer - 700, yer + 500
for ad, p in [("sabit 800", sabit_parcala(800)), ("sabit 800 + %15 örtüşme", sabit_parcala(800, 0.15)), ("madde madde", madde_parcala())]:
    kendi = [x for x in p if x["belge"] == "lisans-yonetmeligi-2026.txt"]
    print(f"── {ad} · üç belgede {len(p)} parça")
    if "örtüşme" in ad:
        for x in kendi:
            if x["bas"] < yer + 80 and x["son"] > yer:
                print(f'   parça {x["bas"]}–{x["son"]}: …{x["metin"][-90:]!r}')
    else:
        kes = sorted({x["bas"] for x in kendi if a < x["bas"] < b}); parcali, son = "", a
        for k in kes:
            parcali += m[son:k] + "▌▌▌"; son = k
        print("   …" + (parcali + m[son:b]).replace("\n\n", " ⏎ ") + "…")
    print()
''')
    d.md("## H8·5 · Chroma: ekle, ara, cevapla")
    d.kod(DEPO); d.kod(CEVAP)
    d.kod(r'''
depo = depo_kur("yonetmelik", madde_parcala())
print(len(depo["parcalar"]), "parça saklandı\n")
soru = "Sınava geç kalırsam içeri alınır mıyım?"
c = rag(depo, soru); goster(soru, c)
print("Hatırlatma istemin sonunda olmasaydı:", sor(istem_kur(soru, c["bulunan"], hatirlat=False))["cevap"], "\n")
print("── Modele giden istemin tamamı ──\n")
for x in istem_kur(soru, c["bulunan"]):
    print(f'[{x["role"]}]\n{x["content"]}\n')
''')
    d.md("## H8·6 · Belgede olmayan sorular\n\nArama her zaman bir şey getirir; alakasız olsa bile. “Yok” demek modelin işidir.")
    d.kod(r'''
for s in SORU_DOSYASI["belgede_yok"]:
    goster(s["soru"], rag(depo, s["soru"])); print("   (Beklenen:", s["not"] + ")\n")
''')
    d.md("## H8·7 · Aramanın kaçırdıkları\n\nİki soru: biri **madde numarasıyla**, biri gündelik dille soruyor. Doğru parça kaçıncı sırada?")
    d.kod(r'''
kacan = [SORU_DOSYASI["madde_no"][0]] + [s for s in SORULAR if s["soru"].startswith(("Cumartesi günü", "Finalden en az"))]
for s in kacan:
    yer = BELGELER[s["belge"]].index(s["alinti"])
    hepsi = ara(depo, gom([s["soru"]])[0], len(depo["parcalar"]))
    sira = next((i for i, p in enumerate(hepsi, 1) if p["belge"] == s["belge"] and p["bas"] <= yer < p["son"]), None)
    print(f'{s["soru"]}\n   doğru yer: {s["belge"]}, {s["madde"]} → {sira}. sırada\n   ilk üç: ' + " | ".join(f'{p["belge"].split("-")[0]} {p["madde"]}' for p in hepsi[:3]) + "\n")
''')
    d.md("**Hafta 9'a köprü:** Madde numarası, ders kodu, ürün kodu gibi kesin eşleşmeler anlam aramasının zayıf yeridir; kelime aramasıyla birleştirmek (hibrit arama) gelecek haftanın konusu.")
    d.md("## Yedek · Parçalama ölçümünün tamamı (lab 4. adım)\n\nDers öncesi bir kez çalıştırın; sınıfın bulacağı tabloyu önceden görün.")
    d.kod(OLCUM); d.kod(AYARLAR)
    d.yaz(KOK / "hafta-08/demo.ipynb")


# ═══════════════════════════════════════════════════════════ LAB
def lab():
    d = Defter()
    d.md(f"""
# Hafta 8 · Lab: Belgelerinizden cevap

> ⚠️ **Bu not defteri Colab'da çalışmaz.** Kendi bilgisayarınızda, **Ollama** açıkken ve `hafta-08` klasörünün içinden çalıştırın.

Üç SDÜ yönetmeliğinden cevap veren ve **kaynağını gösteren** bir sistem kuracaksınız. Sonra en önemli ayarını, belgeyi nasıl
böldüğünüzü, cevabı bilinen 100 soruyla ölçeceksiniz.

| Adım | Süre | Ne yapacaksınız? |
|---|---|---|
| 1 · Kurulum | 8 dk | Gömme modeli ve belgeler hazır mı? |
| 2 · Benzerlik | 7 dk | Önce tahmin, sonra ölçüm: Hangi iki cümle yakın? |
| 3 · Hattı kur | 15 dk | Parçala → göm → sakla → ara → cevapla |
| 4 · Ölç | 20 dk | 5 parçalama ayarı × 100 soru; en iyi ve en kötüyle 12 cevap |
| 5 · Karar ve teslim | 10 dk | `sonuclar.md` |

Dersten önce:
{HAZIRLIK}
**Bu bir ders malzemesidir:** Metinler yönetmeliklerin 21.12.2026 tarihli kopyasıdır ve her kural herkese uygulanmaz
(lisans yönetmeliğinin Geçici Madde 1'ine bakın). Kendi durumunuz için öğrenci işlerine sorun.
""")
    d.md("## Adım 1 · Kurulum (8 dk)")
    d.kod(KURULUM); d.kod(BELGE)
    d.kod(r'''
v = gom(["Merhaba"])[0]
print(f"{GOMME}: 'Merhaba' → {len(v)} sayıdan oluşan bir vektör. İlk beşi: {[round(x, 3) for x in v[:5]]}")
''')
    d.md("""
Hata aldıysanız: `not found` → `ollama pull bge-m3`; bağlanamadı → Ollama uygulamasını açın.

## Adım 2 · Benzerlik (7 dk)

**Önce tahmin edin:** Aşağıdaki beş cümleden hangi ikisi birbirine en yakın çıkacak? En uzak çift hangisi? Kâğıda yazın, sonra çalıştırın.
""")
    d.kod(r'''
CUMLELER = ["Okulu bıraktım.", "Üniversiteden ayrıldım.", "Anahtarı masaya bıraktım.",
            "Harcımı yatırdım.", "Yemekhane saat kaçta açılıyor?"]
v = gom(CUMLELER)
print("      " + "".join(f"  ({i})  " for i in range(1, 6)))
for i, (c, a) in enumerate(zip(CUMLELER, v), 1):
    print(f"({i})  " + " ".join(f"{benzerlik(a, b):6.2f}" for b in v) + f"   {c}")
''')
    d.md("""
- (1) ile (3) aynı kelimeyi, (1) ile (2) aynı anlamı taşıyor. Model hangisini daha yakın buldu?
- Alakasız cümlelerin benzerliği sıfır mı? Demek ki sayının kendisine değil **sırasına** bakılır.
- **Modeli yanıltın:** “Kaydımı dondurmak istiyorum.” · “Okula bir dönem ara vermek istiyorum.” · “Dondurma yemek istiyorum.” üçlüsünü deneyin. Siz de böyle bir üçlü bulabilir misiniz?

## Adım 3 · Hattı kur (15 dk)

**3a · Parçala.** İki yol var: metne bakmadan eşit dilimler (`sabit_parcala`) ve belgenin kendi sınırlarından bölme (`madde_parcala`): her madde ayrı parça, 800 karakteri aşan madde de fıkra sınırından bölünür.
""")
    d.kod(PARCALA)
    d.kod(r'''
for ad, p in [("sabit 800", sabit_parcala(800)), ("madde madde", madde_parcala())]:
    print(f"── {ad}: {len(p)} parça. Onuncusu ({p[9]['belge']}, {p[9]['madde']}):\n{p[9]['metin']}\n")
''')
    d.md("İlk parçanın başına ve sonuna bakın: Cümle ortasından mı başlıyor? Yalnızca bu parçayı okusanız ne anlardınız?\n\n**3b · Göm ve sakla.** Her parçanın vektörü, metni ve kaynağı (belge, madde) Chroma'ya konur.")
    d.kod(DEPO)
    d.md("**3c · Ara ve cevapla.** Bulunan üç parça numaralanıp isteme konur; model yalnızca bunlara dayanarak cevap verir ve numara gösterir.")
    d.kod(CEVAP)
    d.kod(r'''
depo = depo_kur("ilk-deneme", sabit_parcala(800))
for soru in ["Sınava geç kalırsam içeri alınır mıyım?", "Yaz okulunda en fazla kaç kredilik ders alabilirim?", "Zorunlu staj kaç iş günü sürer?"]:
    goster(soru, rag(depo, soru))
''')
    d.md("""
**Her soru için bakın:**

1. Cevap bulunan parçalarda gerçekten yazıyor mu? Gösterilen maddeyi `belgeler/` klasöründeki dosyada açıp kontrol edin. **Kaynak numarası, cevabın doğru olduğunun kanıtı değildir.**
2. Üçüncü sorunun cevabı belgelerde **yok**. Model “bulamadım” dedi mi, yoksa bir sayı mı yazdı?
3. Kendi sorunuzu ekleyip deneyin.

## Adım 4 · Ölç (20 dk)

**4a · Arama doğru parçayı buluyor mu?** 100 sorunun her birinin cevabını taşıyan cümle belli. Beş ayar için sayıyoruz:

| Sütun | Anlamı |
|---|---|
| Kesilen alıntı | Cevabı taşıyan cümle iki parçaya bölündü; hiçbir parçada tam değil |
| İlk 3'te | Doğru parça en yakın üç parça arasında |
| 3 parçanın uzunluğu | Modele giden metin: Ne kadar çoksa o kadar yavaş ve gürültülü (Hafta 6) |
| Aynı bütçeyle | Bütün ayarlara eşit yer verilseydi (2.400 karakter) kaç soru bulunurdu |

**Tahmin edin:** Hangi ayar kazanacak? Örtüşme en çok hangi sütunu değiştirecek?
""")
    d.kod(OLCUM); d.kod(AYARLAR)
    d.md("""
**Tartışın:**

- “İlk 3'te” sütununda kazanan ile “Aynı bütçeyle” sütununda kazanan aynı mı? Değilse neden?
- Büyük parçalar üç tane gelince belgelerin ne kadarını modele vermiş oluyorsunuz?
- İki ayar arasında üç dört soruluk fark varsa bu gerçek bir fark mı, gürültü mü?

**4b · Doğru parça, doğru cevap demek mi?** “Aynı bütçeyle” sütununun en iyisi ve en kötüsüyle 12 soruyu uçtan uca cevaplatıyoruz.
`✓/✕` otomatik bir ön kontrol: cevapta beklenen sayı ya da terim geçiyor mu? **Son sözü siz okuyarak söyleyin.**
""")
    d.kod(r'''
sirali = sorted(SONUC, key=lambda x: x["ayni"])
CEVAPLAR = {}
for x in [sirali[-1], sirali[0]]:
    print(f'════ {x["ad"]}')
    satirlar = []
    for s in CEKIRDEK:
        c = rag(x["depo"], s["soru"])
        buldu = any(dogru_parca(p, s) for p in c["bulunan"]); tuttu = bool(re.search(s["anahtar"], c["cevap"], re.I))
        satirlar.append((buldu, tuttu))
        print(f'parça {"✓" if buldu else "✕"} · cevap {"✓" if tuttu else "✕"}  {s["soru"]}\n      model   : {c["cevap"][:230]!r}\n      beklenen: {s["cevap"]}  ({s["madde"]})')
    CEVAPLAR[x["ad"]] = satirlar
    print(f'→ doğru parça {sum(b for b, _ in satirlar)}/12 · cevap (ön kontrol) {sum(t for _, t in satirlar)}/12\n')
''')
    d.md("""
En öğretici satırlar uyuşmayanlar:

- **parça ✓, cevap ✕:** Arama işini yaptı, model yanlış okudu ya da ön kontrol kaçırdı. Hangisi?
- **parça ✕, cevap ✓:** Model şans eseri mi bildi, başka bir parçadan mı buldu, uydurdu mu?
- **ikisi de ✓:** Yine de okuyun. Sayı doğru, ama doğru yönetmelikten mi? (İlk soruda yaz okulu kuralına bakın.)

“Ortalamam 3,20” sorusuna iki ayarda ayrı ayrı bakın: 2.400 karakterlik dilimler Madde 26'daki kuralı ortadan kesiyor.

## Adım 5 · Karar ve teslim (10 dk)
""")
    d.kod(r'''
satir = ["# Hafta 8 · Lab sonuçları", "", f"Tarih: {date.today().isoformat()} · Gömme: {GOMME} · Cevap: {MODEL}", "",
         "## 1 · Parçalama ayarları (100 soru)", "", tablo(SONUC), "",
         "## 2 · Uçtan uca cevap (12 soru, otomatik ön kontrol)", "", "| Ayar | Doğru parça ilk 3'te | Cevap |", "|---|---|---|"]
satir += [f"| {ad} | {sum(b for b, _ in s)}/12 | {sum(t for _, t in s)}/12 |" for ad, s in CEVAPLAR.items()]
satir += ["", "Cevapları okuyunca düzelttiğim satırlar: (yazın)", "",
          "## 3 · Kararım", "",
          "- Bu belgeler için seçtiğim ayar ve nedeni: (yazın)",
          "- Hangi ayar hangi tür soruda daha iyi: (yazın)",
          "- Doğru parça geldiği hâlde yanlış cevaplanan bir soru: (yazın)", ""]
Path("sonuclar.md").write_text("\n".join(satir), encoding="utf-8")
print("\n".join(satir))
''')
    d.md("**Teslim:** `lab.ipynb` (çıktılarıyla) ve `sonuclar.md` → GitHub deponuzda `hafta-08/`.")
    d.md("""
## İsteğe bağlı · Aramanın kaçırdığı sorular

En iyi ayarın ilk üçe sokamadığı soruları listeler. Birini seçin: Soru hangi kelimeyi kullanıyor, metin hangisini?
""")
    d.kod(r'''
en_iyi = sirali[-1]
for s, v in zip(SORULAR, SORU_V):
    b = ara(en_iyi["depo"], v, 3)
    if not any(dogru_parca(p, s) for p in b):
        print(f'✕ {s["soru"]}\n    metin : {s["alinti"][:110]}  ({s["belge"].split("-")[0]}, {s["madde"]})\n    gelen : ' + " | ".join(f'{p["belge"].split("-")[0]} {p["madde"]}' for p in b))
''')
    d.yaz(KOK / "hafta-08/lab.ipynb")


if __name__ == "__main__":
    demo()
    lab()
