# -*- coding: utf-8 -*-
"""hafta-05/demo.ipynb (hoca) ve hafta-05/lab.ipynb (öğrenci) üreticisi.

Her iki not defteri de **Colab'da değil, kullanıcının kendi makinesinde** çalışır:
yerel Ollama gerekir. Bu, demo kuralının bilinçli istisnasıdır ve not defterlerinin
başında yazılıdır.

Kullanım (proje kökünden):
  python3 sunumlar/_uretici/h05_nb_uret.py
"""
import json
from pathlib import Path

KOK = Path(__file__).resolve().parent.parent.parent
V = json.loads((KOK / "interaktif/src/veri/h04-veri.json").read_text(encoding="utf-8"))
S0 = V["sistem"]["S0"]["tr"]
GOREV = V["gorev"]["tr"]

MODEL = "qwen3.5:2b"
KUCUK = "qwen3.5:0.8b"


# ───────────────────────── not defteri iskeleti ─────────────────────────
class Defter:
    def __init__(self):
        self.h = []

    def md(self, t):
        self.h.append({"cell_type": "markdown", "metadata": {},
                       "source": t.strip("\n").splitlines(keepends=True)})

    def kod(self, t):
        self.h.append({"cell_type": "code", "metadata": {}, "execution_count": None,
                       "outputs": [], "source": t.strip("\n").splitlines(keepends=True)})

    def yaz(self, yol):
        nb = {"cells": self.h,
              "metadata": {"kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
                           "language_info": {"name": "python", "version": "3.11"}},
              "nbformat": 4, "nbformat_minor": 5}
        Path(yol).parent.mkdir(parents=True, exist_ok=True)
        Path(yol).write_text(json.dumps(nb, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        print(f"✔ {yol} ({len(self.h)} hücre)")


# ───────────────────────── paylaşılan kod blokları ─────────────────────────
UYARI = """
> ⚠️ **Bu not defteri Colab'da çalışmaz.** Derslerdeki diğer not defterlerinin aksine
> bu dosya **kendi bilgisayarınızda** çalışır: modeli kendi makineniz çalıştıracak.
> Jupyter, VS Code ya da `jupyter lab` ile açın. Tek gereksinim: kurulu ve çalışan **Ollama**.
"""

KURULUM = f'''
import json, os, re, time, platform, subprocess
from datetime import date
from openai import OpenAI, APIStatusError, APIConnectionError

MODEL = "{MODEL}"                 # ders modeli; makineniz zorlanıyorsa "{KUCUK}"
ISTEMCI = OpenAI(base_url="http://localhost:11434/v1/", api_key="ollama")   # anahtar yok sayılır


def iste(mesajlar, model=None, sicaklik=0, ham=False, istemci=None, **ek):
    """Tek istek. Yerel modelde sınır yok: hata olursa gerçek bir hatadır, susup beklemeyiz."""
    try:
        cevap = (istemci or ISTEMCI).chat.completions.create(
            model=model or MODEL, messages=mesajlar, temperature=sicaklik, **ek)
    except APIConnectionError:
        raise RuntimeError("Ollama'ya bağlanılamadı. Terminalde `ollama serve` çalışıyor mu?") from None
    return cevap if ham else (cevap.choices[0].message.content or "")
'''

OLCUM = '''
YORUMLAR = [
    ("Kargo ertesi gün geldi, ürün tam anlatıldığı gibi. Teşekkürler.", "olumlu", 5),
    ("Ekranı çok güzel ama pil yarım günü zor çıkarıyor.", "karışık", 3),
    ("Harika! İkinci gün açılmaz oldu, tam da beklediğim gibi.", "olumsuz", 1),
    ("Satıcı iade talebime üç haftadır cevap vermiyor.", "olumsuz", 1),
    ("Fiyatına göre idare eder, çok beklentiye girmeyin.", "karışık", 3),
    ("Kutudan çizik çıktı ama değişim hızlı yapıldı, şimdi memnunum.", "olumlu", 4),
]
OLCUMLER = {}     # ad -> (duygu, puan±1, bozuk JSON, toplam saniye, token/s)


def oku(metin):
    """Cevaptaki ilk {...} bloğunu JSON olarak okumayı dener."""
    m = re.search(r"\\{.*\\}", metin or "", re.S)
    try:
        return json.loads(m.group(0)) if m else None
    except json.JSONDecodeError:
        return None


def olc(ad, sistem, model=None, istemci=None, sessiz=False, **ek):
    """6 etiketli yorumu puanlatır: duygu doğruluğu, puan ±1, bozuk JSON, hız."""
    dogru = yakin = bozuk = 0
    sure = 0.0
    uretilen = 0
    for yorum, d_duygu, d_puan in YORUMLAR:
        t0 = time.perf_counter()
        c = iste([{"role": "system", "content": sistem},
                  {"role": "user", "content": f"{GOREV}\\n<yorum>\\n{yorum}\\n</yorum>"}],
                 model=model, ham=True, istemci=istemci, **ek)
        sure += time.perf_counter() - t0
        uretilen += (c.usage.completion_tokens or 0) if c.usage else 0
        v = oku(c.choices[0].message.content)
        if v is None:
            bozuk += 1
            v = {}
        dogru += v.get("duygu") == d_duygu
        try:
            yakin += abs(int(v.get("puan")) - d_puan) <= 1
        except (TypeError, ValueError):
            pass
        if not sessiz:
            print(f"  {str(v.get('duygu')):8} {str(v.get('puan')):4} (doğru: {d_duygu} {d_puan})  {yorum[:40]}")
    hiz = uretilen / sure if sure else 0
    OLCUMLER[ad] = (dogru, yakin, bozuk, sure, hiz)
    print(f"→ {ad}: duygu {dogru}/6 · puan ±1 {yakin}/6 · bozuk JSON {bozuk}/6 · "
          f"{sure:.1f} sn · {hiz:.1f} token/s\\n")
'''

GGUF_OKU = '''
import struct

BOY = {0: 1, 1: 1, 2: 2, 3: 2, 4: 4, 5: 4, 6: 4, 7: 1, 10: 8, 11: 8, 12: 8}
BICIM = {4: "<I", 5: "<i", 6: "<f", 7: "<?", 10: "<Q", 11: "<q", 12: "<d"}


def gguf_yolu(model):
    """`ollama show --modelfile` çıktısındaki FROM satırından dosyanın yerini bulur."""
    c = subprocess.run(["ollama", "show", "--modelfile", model], capture_output=True, text=True)
    for satir in c.stdout.splitlines():
        if satir.startswith("FROM "):
            aday = satir[5:].strip()
            if "/" in aday or "\\\\" in aday:       # model adı değil, dosya yolu
                return aday
    raise RuntimeError("FROM satırında dosya yolu yok. `ollama show --modelfile` çıktısına bakın.")


def gguf_kunye(yol, goster=("general.", "context_length", "block_count", "head_count", "tokenizer.")):
    """Dosyanın başındaki künyeyi okur. Ağırlıklara hiç dokunmaz."""
    with open(yol, "rb") as f:
        if f.read(4) != b"GGUF":
            raise ValueError("Bu bir GGUF dosyası değil.")
        surum, tensor, kv = struct.unpack("<IQQ", f.read(20))
        print(f"sürüm {surum} · {tensor} tensör · {kv} künye alanı\\n")

        def metin():
            (n,) = struct.unpack("<Q", f.read(8))
            return f.read(n).decode("utf-8", "replace")

        def deger(tip):
            if tip == 8:
                return metin()
            if tip == 9:                                  # dizi
                ic, uzunluk = struct.unpack("<IQ", f.read(12))
                if ic == 8:
                    for _ in range(uzunluk):              # metin dizisi: tek tek atla
                        (n,) = struct.unpack("<Q", f.read(8)); f.seek(n, 1)
                else:
                    f.seek(uzunluk * BOY.get(ic, 0), 1)
                return f"[{uzunluk} öğe]"
            if tip in BICIM:
                return struct.unpack(BICIM[tip], f.read(BOY[tip]))[0]
            f.seek(BOY.get(tip, 0), 1)
            return "(atlandı)"

        for _ in range(kv):
            ad = metin()
            (tip,) = struct.unpack("<I", f.read(4))
            d = str(deger(tip))
            if any(p in ad for p in goster):
                print(f"{ad:34} {d[:62] + ('…' if len(d) > 62 else '')}")
'''

SEMA = '''
from typing import Literal
from pydantic import BaseModel, ConfigDict


class Puanlama(BaseModel):
    model_config = ConfigDict(extra="forbid")
    gerekce: str
    duygu: Literal["olumlu", "olumsuz", "karışık"]
    puan: Literal[1, 2, 3, 4, 5]


SEMA = {"type": "json_schema",
        "json_schema": {"name": "puanlama", "strict": True, "schema": Puanlama.model_json_schema()}}
'''

SISTEM_YAZ = f'SISTEM = """{S0}"""\nGOREV = {GOREV!r}'


# ═══════════════════════════ DEMO (hoca) ═══════════════════════════
def demo():
    d = Defter()
    d.md(f"""
# Hafta 5 · Ders demoları

Derste slaytların arasında çalıştırılacak canlı örnekler. Her bölüm bir slayt numarasına bağlı.

{UYARI}

**Ders öncesi hazırlık (bir kez):**

```bash
ollama pull {MODEL}
ollama pull {MODEL}-q8_0      # Bölüm 4 için; yoksa o bölüm atlanır
pip install openai pydantic
```

| Bölüm | Slayt | Ne gösteriyor? |
|---|---|---|
| H5·1 | Dosyanın içi | Model dosyası gerçekten "GGUF" ile başlıyor; künye, sözlük, şablon |
| H5·2 | Tek satır fark | H3'teki kodun tek satırı değişiyor, yorum yerel modele gidiyor |
| H5·3 | Ölçüm | Aynı 6 yorum yerelde: doğruluk ve token/s |
| H5·4 | Şema | Şema yerelde çalışıyor, Ollama cloud'da çalışmıyor |
| H5·5 | Nicemleme | Aynı modelin q4_K_M ve q8_0 sürümleri yan yana |
""")

    d.md("## Kurulum")
    d.kod(KURULUM)
    d.kod(SISTEM_YAZ)

    # ── H5·1 ──
    # ── H5·1 ──
    d.md("""
## H5·1 · Dosyanın içi

Slaytta "dosyanın içinde künye, sözlük, sohbet şablonu ve ağırlıklar var" dedik. Şimdi açıp bakalım.
Aşağıdaki kod ağırlıklara hiç dokunmuyor: Dosyanın yalnızca baş kısmını okuyor.
""")
    d.kod(GGUF_OKU)
    d.kod("""
yol = gguf_yolu(MODEL)
print(yol, "\\n")
gguf_kunye(yol)
""")
    d.md("""
**Tahtaya yazılacak üç sayı:** bağlam uzunluğu, katman sayısı (`block_count`) ve sözlükteki token sayısı.
Sonuncusu H2'ye bağlanıyor: Modelin sözlüğü modelle birlikte, aynı dosyanın içinde geliyor.

Şimdi sohbet şablonunu görelim — H3'te yazdığınız `messages` listesini tek metne çeviren kalıp bu.
""")
    d.kod("""
c = subprocess.run(["ollama", "show", "--modelfile", MODEL], capture_output=True, text=True)
icinde = False
for satir in c.stdout.splitlines():
    if satir.startswith("TEMPLATE"):
        icinde = True
    if icinde:
        print(satir)
        if satir.count('\"\"\"') and not satir.startswith("TEMPLATE"):
            break
""")
    d.md("""
**Sınıfa sorun:** Bu kalıbı bozarsanız ne olur? (Model sistem mesajını göremez ya da nerede duracağını
bilemez. Şablon modelin bir parçasıdır — istemin değil.)
""")

    d.md("""
## H5·2 · Tek satır fark

H3 ve H4 boyunca kullandığımız kod bu. Değişen **tek şey** `base_url`: istek
`openrouter.ai` yerine `localhost:11434`'e gidiyor. Model adı da yerel modelin adı.
Kütüphane aynı, fonksiyon aynı, istem aynı, çıktı biçimi aynı.
""")
    d.kod('''
yorum = "Harika! İkinci gün açılmaz oldu, tam da beklediğim gibi."
print(iste([{"role": "system", "content": SISTEM},
            {"role": "user", "content": f"{GOREV}\\n<yorum>\\n{yorum}\\n</yorum>"}]))
''')
    d.md("""
**Sınıfa sorun:** Bu istek sırasında bilgisayar internete çıktı mı? (Hayır — ağ kablosunu
çekip hücreyi yeniden çalıştırmak en ikna edici gösterimdir.)
""")

    # ── H5·2 ──
    d.md("""
## H5·3 · Ölçüm: aynı 6 yorum, bu kez yerelde

H4'teki `olc()` düzeneğinin aynısı; iki sütun eklendi: **süre** ve **token/s**.
Bulut modelinde hız sağlayıcının yüküne bağlıydı; burada doğrudan makinenizin hızı.
""")
    d.kod(OLCUM)
    d.kod('olc(f"yerel · {MODEL}", SISTEM)')
    d.md("""
**Sınıfa sorun:** Bu sayı H4'teki bulut sayısından düşükse bu modeli çöpe mi atarız?
(Hayır: Hangi iş için yeterli olduğu ayrı bir soru. Ayrıca istem değiştirilerek ölçüm
tekrarlanabilir — ve yerelde bu bedava.)
""")

    # ── H5·3 ──
    d.md("""
## H5·4 · Şema: yerelde çalışıyor, bulutta çalışmıyor

Ollama yerelde JSON şemasını destekliyor (`response_format`). Aynı istek **Ollama cloud**
modeline gönderildiğinde desteklenmiyor. H3'teki dersin birebir tekrarı: *aynı SDK, aynı
alan, farklı sağlayıcı → farklı davranış.*
""")
    d.kod(SEMA)
    d.kod('''
yorum = "Ekranı çok güzel ama pil yarım günü zor çıkarıyor."
c = iste([{"role": "system", "content": SISTEM},
          {"role": "user", "content": f"{GOREV}\\n<yorum>\\n{yorum}\\n</yorum>"}],
         ham=True, response_format=SEMA)
print("yerel + şema →", c.choices[0].message.content)
''')
    d.md("""
Şimdi aynı isteği Ollama'nın **bulut** modeline gönderiyoruz. Bu hücre bir anahtar ister
(`ollama signin` ya da `OLLAMA_API_KEY`) ve **hata vermesi beklenir** — gösterilmek istenen de bu.
""")
    d.kod('''
import os

BULUT = OpenAI(base_url="https://ollama.com/v1", api_key=os.environ.get("OLLAMA_API_KEY", "yok"))
MODEL_BULUT = "gemma4:cloud"

for ad, ek in [("şemasız", {}), ("şemalı", {"response_format": SEMA})]:
    try:
        c = iste([{"role": "system", "content": SISTEM},
                  {"role": "user", "content": f"{GOREV}\\n<yorum>\\n{yorum}\\n</yorum>"}],
                 model=MODEL_BULUT, istemci=BULUT, ham=True, **ek)
        print(f"bulut {ad:8} → {c.choices[0].message.content[:90]}")
    except APIStatusError as h:
        print(f"bulut {ad:8} → HATA {h.status_code}: {str(h)[:110]}")
    except RuntimeError as h:
        print(f"bulut {ad:8} → {h}")
''')
    d.md("""
**Tahta notu:** Aynı kod · aynı alan · biri çalışıyor, biri çalışmıyor. Bu yüzden H3'te
"şema isteyin ama cevabı yine de doğrulayın" demiştik. Kural değişmedi, sağlayıcı değişti.
""")

    # ── H5·4 ──
    d.md(f"""
## H5·5 · Nicemleme: q4_K_M ve q8_0 yan yana

Aynı model, iki farklı nicemleme. Dosya boyutu 1,9 GB ve 2,7 GB; soru şu: **doğruluk da
değişiyor mu?** 6 yorumluk ölçüm bunu kanıtlamaz (örnek sayısı çok az) ama farkın
*büyüklük mertebesini* gösterir.

`ollama pull {MODEL}-q8_0` yapılmamışsa bu hücre atlanır.
""")
    d.kod(f'''
SURUMLER = ["{MODEL}", "{MODEL}-q8_0"]
mevcut = subprocess.run(["ollama", "list"], capture_output=True, text=True).stdout

for m in SURUMLER:
    if m.split(":")[0] not in mevcut or (m.endswith("q8_0") and "q8_0" not in mevcut):
        print(f"atlandı: {{m}} indirilmemiş (ollama pull {{m}})")
        continue
    olc(m, SISTEM, model=m, sessiz=True)

print(f"{{'Sürüm':24}} {{'Duygu':8}} {{'Puan ±1':9}} {{'token/s':9}}")
for m in SURUMLER:
    if m not in OLCUMLER:
        continue
    dg, yk, bz, sr, hz = OLCUMLER[m]
    print(f"{{m:24}} {{str(dg) + '/6':8}} {{str(yk) + '/6':9}} {{hz:<9.1f}}")
''')
    d.md("""
**Kapanış cümlesi:** Daha az bit, daha az bellek ve daha hızlı cevap getirdi. Doğruluk
farkı bu küçük kümede görünmeyebilir — *görünmemesi, yok olduğu anlamına gelmez.*
Karar vermek için kendi işinizin verisiyle, daha çok örnekle ölçersiniz.
""")

    d.yaz(KOK / "hafta-05/demo.ipynb")


# ═══════════════════════════ LAB (öğrenci) ═══════════════════════════
def lab():
    d = Defter()
    d.md(f"""
# Hafta 5 · Lab: Yerel model, aynı ölçüt

{UYARI}

Bugün H3 ve H4'te kurduğunuz yorum puanlayıcıyı **internete hiç çıkmadan** çalıştıracak,
sonra iki dünyayı aynı ölçütle karşılaştıracaksınız.

| Adım | Süre | Ne yapacaksınız? |
|---|---|---|
| 1 · Doğrulama | 5 dk | Ollama çalışıyor mu, model inmiş mi |
| 2 · Tek satır fark | 5 dk | H3'teki kodun tek satırını değiştirin |
| 3 · Ölçüm | 15 dk | Aynı 6 etiketli yorum: doğruluk, puan ±1, token/s |
| 4 · Şema | 10 dk | Şema yerelde çalışıyor mu? Ollama cloud'da? |
| 5 · Karşılaştırma | 15 dk | H4'ün bulut tablosu ile yerel tablo yan yana |
| 6 · Teslim | 10 dk | `sonuclar.md` → GitHub `hafta-05/` |

**Kurulum H4 ödeviydi.** Kuramadıysanız ikinci adımın altındaki *yedek plan* kutusuna bakın:
ölçümü yine de yapacaksınız.

**Yerel istek ücretsiz ve sınırsızdır.** H4'te günde 50 istekle sınırlıydınız; burada bir
ölçümü istediğiniz kadar tekrarlayabilirsiniz. Bu da bir ders: Ölçümün bedeli düşünce
daha çok ölçersiniz.
""")

    # ── 1 ──
    d.md(f"""
## Adım 1 · Doğrulama (5 dk)

Üç komut. Hepsi hatasız çalışmalı. (`!` ile başlayan satırlar not defterinden kabuk komutu çalıştırır.)
""")
    d.kod("!ollama --version")
    d.kod("!ollama list")
    d.md(f"""
Listede `{MODEL}` görünmüyorsa indirin (yaklaşık 1,9 GB):

```bash
ollama pull {MODEL}
```

Makineniz 8 GB RAM'den azsa ya da çok yavaşsa `{KUCUK}` kullanın ve bunu
`sonuclar.md`'ye yazın — ölçümünüz o modelin ölçümü olur.
""")
    d.kod("!pip install -q openai pydantic")
    d.kod(KURULUM)
    d.kod('''
print(iste([{"role": "user", "content": "Tek cümleyle: yerel model ne demek?"}]))
''')
    d.md("""
`ollama ps` çalışan modeli ve ne kadar bellek tuttuğunu gösterir. İlk istekten sonra bakın:
""")
    d.kod("!ollama ps")
    d.md("""
**Not edin:** `SIZE` sütunundaki sayı dosya boyutundan büyüktür. Aradaki fark çalışma payı
ve bağlam (KV) belleğidir — V5.1 hesaplayıcısındaki `×1,2` çarpanı tam da bu.
""")

    # ── 2 ──
    d.md("""
## Adım 2 · Tek satır fark (5 dk)

H3'teki istemi (`SISTEM`) ve görevi aynen kullanıyoruz. Kodda değişen tek şey yukarıdaki
`base_url` satırıydı. Aynı yorum, aynı istem, farklı makine.
""")
    d.kod(SISTEM_YAZ)
    d.kod('''
yorum = "Harika! İkinci gün açılmaz oldu, tam da beklediğim gibi."
print(iste([{"role": "system", "content": SISTEM},
            {"role": "user", "content": f"{GOREV}\\n<yorum>\\n{yorum}\\n</yorum>"}]))
''')
    d.md("""
**Deneyin:** Wi-Fi'yi kapatıp hücreyi yeniden çalıştırın. Cevap hâlâ geliyor mu?

> **Yedek plan — kuramayanlar için.** Ölçümü yapmamak seçenek değil; iki yol var:
> **(a) Ollama cloud:** `ollama signin` ile anahtar alın, yukarıdaki istemciyi
> `OpenAI(base_url="https://ollama.com/v1", api_key=...)` ve modeli `gemma4:cloud` yapın.
> Kod aynı kalır — ama *veriniz artık internete çıkar* ve bu, Adım 5'te yazacağınız
> karşılaştırmanın bir satırı olur.
> **(b) Colab:** Colab'da `!curl -fsSL https://ollama.com/install.sh | sh` ile Ollama
> kurulabilir; ölçüm çalışır ama makine sizin değildir, hız sayınız sınıfın geri kalanıyla
> karşılaştırılamaz. `sonuclar.md`'de hangi yolu kullandığınızı yazın.
""")

    # ── 3 ──
    d.md("""
## Adım 3 · Ölçüm (15 dk)

H4'teki `olc()` düzeneği, **aynı 6 etiketli yorum**, aynı ölçüt. İki sütun yeni: toplam
süre ve token/s. Böylece yerel ile bulutu *aynı cetvelle* karşılaştırabileceksiniz.
""")
    d.kod(OLCUM)
    d.kod('olc(f"yerel · {MODEL}", SISTEM)')
    d.md("""
**Tahmin edin, sonra çalıştırın:** Aynı istemi ikinci kez ölçerseniz aynı sayıyı mı alırsınız?
(Sıcaklık 0; ama yerel çalıştırmada da küçük dalgalanmalar olabilir.)
""")
    d.kod('olc(f"yerel · {MODEL} · 2. ölçüm", SISTEM)')
    d.md("""
İki ölçüm arasındaki fark, **gürültü tabanınız**dır: Bundan küçük farklara "iyileşme" demeyin.
H4'te 6 yorumda 1 farkın gürültü olabileceğini söylemiştik; şimdi bunu kendi sayınızla gördünüz.
""")

    # ── 4 ──
    d.md("""
## Adım 4 · Şema (10 dk)

H3'te strict JSON şeması kullanmıştık. Yerelde de çalışıyor mu?
""")
    d.kod(SEMA)
    d.kod('olc("yerel · şemalı", SISTEM, response_format=SEMA)')
    d.md("""
**Bakın:** *Bozuk JSON* sütunu şemasız ölçümde kaçtı, şemalı ölçümde kaç? Şema doğruluğu
artırmaz; **cevabın okunabilir olmasını** garanti eder. İkisi farklı şeydir.

Şimdi aynı isteği **Ollama cloud**'a gönderin. Anahtarınız yoksa bu hücreyi çalıştırmayın,
aşağıdaki açıklamayı okuyup Adım 5'e geçin.
""")
    d.kod('''
import os

BULUT = OpenAI(base_url="https://ollama.com/v1", api_key=os.environ.get("OLLAMA_API_KEY", "yok"))
yorum = "Ekranı çok güzel ama pil yarım günü zor çıkarıyor."

for ad, ek in [("şemasız", {}), ("şemalı", {"response_format": SEMA})]:
    try:
        c = iste([{"role": "system", "content": SISTEM},
                  {"role": "user", "content": f"{GOREV}\\n<yorum>\\n{yorum}\\n</yorum>"}],
                 model="gemma4:cloud", istemci=BULUT, ham=True, **ek)
        print(f"bulut {ad:8} → {c.choices[0].message.content[:90]}")
    except APIStatusError as h:
        print(f"bulut {ad:8} → HATA {h.status_code}: {str(h)[:110]}")
    except RuntimeError as h:
        print(f"bulut {ad:8} → {h}")
''')
    d.md("""
**Beklenen:** Şemasız istek çalışır, şemalı istek hata verir — Ollama cloud yapılandırılmış
çıktıyı desteklemiyor. Aynı SDK, aynı alan, farklı sağlayıcı, farklı davranış.
`sonuclar.md`'ye bir satırla yazın: hangi tarihte, hangi hata koduyla.
""")

    # ── 5 ──
    d.md("""
## Adım 5 · Karşılaştırma (15 dk)

H4'te `sonuclar.md`'ye yazdığınız **bulut** sayılarını aşağıdaki sözlüğe elle girin
(H3 temel istemiyle yaptığınız ölçüm). Sonra tabloyu üretin.
""")
    d.kod('''
# H4'teki sonuclar.md'den: "H3 temel (v2)" satırı
BULUT_H4 = {
    "model": "nvidia/nemotron-3.5-super-vl:free",
    "duygu": 4,        # /6
    "puan": 5,         # /6  (±1)
    "bozuk": 0,        # /6
    "saniye": 0.0,     # ölçmediyseniz 0 bırakın
}
''')
    d.kod('''
yerel_ad = f"yerel · {MODEL}"
dg, yk, bz, sr, hz = OLCUMLER[yerel_ad]

print(f"{'Ölçüt':20} {'Yerel':26} {'Bulut (H4)':26}")
print(f"{'model':20} {MODEL:26} {BULUT_H4['model']:26}")
print(f"{'duygu doğruluğu':20} {str(dg) + '/6':26} {str(BULUT_H4['duygu']) + '/6':26}")
print(f"{'puan ±1':20} {str(yk) + '/6':26} {str(BULUT_H4['puan']) + '/6':26}")
print(f"{'bozuk JSON':20} {str(bz) + '/6':26} {str(BULUT_H4['bozuk']) + '/6':26}")
bulut_sure = f"{BULUT_H4['saniye']:.1f} sn" if BULUT_H4["saniye"] else "—"
print(f"{'6 yorum süresi':20} {f'{sr:.1f} sn ({hz:.1f} tok/s)':26} {bulut_sure:26}")
print(f"{'token maliyeti':20} {'0 (donanım sabit)':26} {'token başına ücret':26}")
print(f"{'veri nereye gitti':20} {'bilgisayardan çıkmadı':26} {'sağlayıcıya':26}")
print(f"{'günlük sınır':20} {'yok':26} {'50 istek':26}")
''')
    d.md("""
**İki cümle yazın** (teslim dosyasına gidecek):

1. Hangi iş için yerel model *yeterli*? Neden?
2. Hangi iş için bulut *gerekli*? Neden?

Cevaplarınız yalnızca doğruluğa bakmasın: gizlilik, maliyet, hız, günlük sınır ve
"internet yokken çalışıyor mu" da birer ölçüttür. Bir ölçütte kaybetmek, o aracı
tümden elemek demek değildir.
""")

    # ── 6 ──
    d.md("""
## Adım 6 · Teslim (10 dk)

Aşağıdaki hücre `sonuclar.md`'yi tarih, **makine özellikleri** ve model adıyla yazar.
Makine bilgisi önemli: Hız sayınız sizin donanımınızın sayısıdır, modelin değil.
""")
    d.kod('''
try:
    import psutil
    ram = f"{psutil.virtual_memory().total / 1024**3:.0f} GB"
except ImportError:
    ram = "(elle yazın)"

satir = ["# Hafta 5 · Lab sonuçları", "",
         f"Tarih: {date.today().isoformat()}", "",
         "## Makine", "",
         f"- İşletim sistemi: {platform.platform()}",
         f"- İşlemci: {platform.processor() or platform.machine()}",
         f"- RAM: {ram}",
         f"- Model: {MODEL}",
         "- Nicemleme etiketi: (ollama show ile bakın, ör. Q4_K_M)",
         "- Yol: yerel Ollama / Ollama cloud / Colab  ← kullandığınızı bırakın", "",
         "## Yerel ölçümler", "",
         "| Ölçüm | Duygu | Puan ±1 | Bozuk JSON | Süre | token/s |", "|---|---|---|---|---|---|"]
for ad, (dg, yk, bz, sr, hz) in OLCUMLER.items():
    satir.append(f"| {ad} | {dg}/6 | {yk}/6 | {bz}/6 | {sr:.1f} sn | {hz:.1f} |")

yerel_ad = f"yerel · {MODEL}"
dg, yk, bz, sr, hz = OLCUMLER[yerel_ad]
satir += ["", "## Yerel ve bulut", "",
          "| Ölçüt | Yerel | Bulut (H4) |", "|---|---|---|",
          f"| model | {MODEL} | {BULUT_H4['model']} |",
          f"| duygu doğruluğu | {dg}/6 | {BULUT_H4['duygu']}/6 |",
          f"| puan ±1 | {yk}/6 | {BULUT_H4['puan']}/6 |",
          f"| bozuk JSON | {bz}/6 | {BULUT_H4['bozuk']}/6 |",
          f"| hız | {hz:.1f} token/s | (H4'te ölçülmediyse —) |",
          "| token maliyeti | 0 | token başına ücret |",
          "| veri nereye gitti | bilgisayardan çıkmadı | sağlayıcıya |",
          "| günlük sınır | yok | 50 istek |",
          "", "## Şema", "",
          "- Yerelde strict şema: (çalıştı / çalışmadı)",
          "- Ollama cloud'da strict şema: (hata kodu ve mesaj)", "",
          "## Gürültü tabanım", "",
          "(Aynı istemi iki kez ölçtünüz. Fark kaçtı? Bundan küçük farklara ne diyeceksiniz?)", "",
          "## Kararım", "",
          "(3–4 cümle: hangi iş yerelde, hangi iş bulutta? Doğruluk dışında hangi ölçüt kararınızı belirledi?)", ""]
open("sonuclar.md", "w", encoding="utf-8").write("\\n".join(satir))
print("\\n".join(satir))
''')
    d.md("""
**Teslim:** `hafta-05/lab.ipynb` (çıktılarıyla birlikte) ve `sonuclar.md` → GitHub deponuzda
`hafta-05/` klasörü.
""")

    # ── isteğe bağlı ──
    d.md(f"""
## İsteğe bağlı · Kendi model dosyanızı açın

Derste "dosyanın içinde künye, sözlük, sohbet şablonu ve ağırlıklar var" dedik. Kendi gözünüzle görün.
Aşağıdaki kod ağırlıklara dokunmaz; dosyanın yalnızca baş kısmını okur, bu yüzden anında biter.
""")
    d.kod(GGUF_OKU)
    d.kod("""
yol = gguf_yolu(MODEL)
print("dosya:", yol)
print("boyut: %.2f GB\\n" % (os.path.getsize(yol) / 1024**3))
gguf_kunye(yol)
""")
    d.md("""
**sonuclar.md'ye yazın:** bağlam uzunluğu, katman sayısı (`block_count`) ve sözlükteki token sayısı.

Son sayı H2'ye bağlanıyor: Modelin sözlüğü ayrı bir dosya değil, modelle aynı dosyanın içinde.
Türkçenin neden daha çok token harcadığını belirleyen de bu sözlük.

Şimdi sohbet şablonunu çıkarın — H3'te yazdığınız `messages` listesini tek metne çeviren kalıp bu:
""")
    d.kod("""
c = subprocess.run(["ollama", "show", "--modelfile", MODEL], capture_output=True, text=True)
icinde = False
for satir in c.stdout.splitlines():
    if satir.startswith("TEMPLATE"):
        icinde = True
    if icinde:
        print(satir)
        if satir.count('\"\"\"') and not satir.startswith("TEMPLATE"):
            break
""")
    d.md("""
Şablonda `.System`, `.Prompt` gibi yer tutucuları ve `<|im_start|>` benzeri özel işaretleri göreceksiniz.
Bunlar sizin istediğiniz şeyler değil; **modelin kendi dosyasından** geliyor. Aynı istemin farklı
modellerde farklı biçimlenmesinin sebebi bu.
""")

    d.md(f"""
## İsteğe bağlı · Nicemleme doğruluğu düşürdü mü?

`ollama pull {MODEL}-q8_0` (2,7 GB) sonra aynı ölçüm. Dosya 1,9 → 2,7 GB; doğruluk?
""")
    d.kod(f'olc("{MODEL}-q8_0", SISTEM, model="{MODEL}-q8_0")')

    d.md(f"""
## İsteğe bağlı · Küçülme nerede kırılıyor?

`ollama pull {KUCUK}` (1,2 GB). Parametre sayısı üçte bire düşüyor. Türkçe duygu
analizinde fark nerede ortaya çıkıyor — duygu etiketinde mi, JSON biçiminde mi?
""")
    d.kod(f'olc("{KUCUK}", SISTEM, model="{KUCUK}")')

    d.md("""
## İsteğe bağlı · Uzun Türkçe metin (H6 köprüsü)

Aynı yorumu 40 kez tekrarlayıp başına ekleyin. Girdi uzadıkça ilk cevaba kadar geçen süre
nasıl değişiyor? Bellek kullanımı (`ollama ps`) ne oluyor? Hafta 6'nın konusu tam burada başlıyor.
""")
    d.kod('''
uzun = ("Kargo ertesi gün geldi, ürün tam anlatıldığı gibi. " * 40)
for n, metin in [("kısa", "Kargo ertesi gün geldi."), ("uzun", uzun)]:
    t0 = time.perf_counter()
    c = iste([{"role": "system", "content": SISTEM},
              {"role": "user", "content": f"{GOREV}\\n<yorum>\\n{metin}\\n</yorum>"}], ham=True)
    sn = time.perf_counter() - t0
    g = c.usage.prompt_tokens if c.usage else 0
    print(f"{n:5} · girdi {g:6} token · {sn:.1f} sn")
''')
    d.kod("!ollama ps")

    d.yaz(KOK / "hafta-05/lab.ipynb")


demo()
lab()
