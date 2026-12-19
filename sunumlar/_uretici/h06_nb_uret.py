# -*- coding: utf-8 -*-
"""hafta-06/demo.ipynb (hoca) ve hafta-06/lab.ipynb (öğrenci) üreticisi.

H5'teki gibi ikisi de Colab'da değil, kullanıcının kendi makinesinde (yerel Ollama) çalışır.
Bağlam boyutunu istek başına ayarlayabilmek ve gerçekten okunan token sayısını
(prompt_eval_count) görebilmek için Ollama'nın kendi /api/chat ucu kullanılır.

Kullanım (proje kökünden):  python3 sunumlar/_uretici/h06_nb_uret.py
"""
import json
from pathlib import Path

KOK = Path(__file__).resolve().parent.parent.parent
MODEL = "qwen3.5:2b"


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


UYARI = """
> ⚠️ **Bu not defteri Colab'da çalışmaz.** Hafta 5'teki gibi kendi bilgisayarınızda,
> kurulu ve çalışan **Ollama** ile çalışır. Ek kütüphane gerekmez.
"""

KURULUM = f'''
import json, os, random, re, subprocess, time, urllib.request
from datetime import date

MODEL = os.environ.get("DERS_MODEL", "{MODEL}")   # makineniz zorlanıyorsa "qwen3.5:0.8b"
ADRES = "http://localhost:11434/api/chat"
DUSUNME_KAPAT = True


def sor(mesajlar, num_ctx=None, model=None, sicaklik=0):
    """Ollama'nın kendi ucuna tek istek. num_ctx verilmezse Ollama'nın varsayılan penceresi kullanılır.
    Dönen sözlükte: cevap, okunan (modelin gerçekten okuduğu girdi token'ı), uretilen, saniye."""
    global DUSUNME_KAPAT
    secenek = {{"temperature": sicaklik, "num_predict": 400}}     # cevap en çok 400 token
    if num_ctx:
        secenek["num_ctx"] = num_ctx
    t0 = time.perf_counter()
    while True:
        istek_govdesi = {{"model": model or MODEL, "messages": mesajlar, "stream": False, "options": secenek}}
        if DUSUNME_KAPAT:
            istek_govdesi["think"] = False      # düşünen modelde cevap öncesi uzun düşünmeyi kapatır: ölçüm hızlanır
        istek = urllib.request.Request(ADRES, data=json.dumps(istek_govdesi).encode("utf-8"),
                                       headers={{"Content-Type": "application/json"}})
        try:
            with urllib.request.urlopen(istek, timeout=900) as c:
                d = json.loads(c.read().decode("utf-8"))
            break
        except urllib.error.HTTPError as h:
            if h.code == 400 and DUSUNME_KAPAT:
                DUSUNME_KAPAT = False           # bu model "think" ayarını tanımıyor: ayarsız yeniden dene
                continue
            raise RuntimeError(f"Ollama hata verdi ({{h.code}}): {{h.read().decode('utf-8', 'ignore')[:200]}}") from None
        except urllib.error.URLError:
            raise RuntimeError("Ollama'ya bağlanılamadı. Ollama çalışıyor mu? (`ollama list` deneyin)") from None
    return {{"cevap": d["message"]["content"], "okunan": d.get("prompt_eval_count", 0),
            "uretilen": d.get("eval_count", 0), "saniye": time.perf_counter() - t0}}
'''

SAMAN = '''
# Samanlık: birbirinden bağımsız, sıradan Türkçe cümleler (hiçbirinde sipariş numarası yok)
_OZNE = ["Kargo şubesi", "Depo sorumlusu", "Mağaza müdürü", "Çağrı merkezi", "Muhasebe birimi", "Teknik servis",
         "Yeni stajyer", "Bölge temsilcisi", "Gece vardiyası", "Kalite ekibi"]
_YUKLEM = ["haftalık raporu salı günü teslim etti", "raf düzenini yeniden planladı", "eski yazıcıyı servise gönderdi",
           "toplantıyı öğleden sonraya aldı", "yeni etiketleri bastırdı", "sayım listesini güncelledi",
           "kırık paletleri ayırdı", "vitrin ışıklarını değiştirdi", "iade kutularını ikinci kata taşıdı",
           "müşteri anketini kapattı"]
_EK = ["ve kimse itiraz etmedi.", "ama sistem bir süre yavaş çalıştı.", "çünkü sezon yaklaşıyordu.",
       "ve kayıtlara not düşüldü.", "ancak yedek parça gecikti.", "ve ertesi sabah kontrol edildi."]


def saman(n_cumle, tohum=0):
    r = random.Random(tohum)
    return [f"{r.choice(_OZNE)} {r.choice(_YUKLEM)} {r.choice(_EK)}" for _ in range(n_cumle)]


# İğneler: uydurma gerçekler. Her denemede farklı bir kişi ve numara kullanılır.
IGNELER = [("Selvi Akın", "48213"), ("Orhan Tezel", "90476"), ("Nermin Kutlu", "31859"),
           ("Bülent Sarp", "62740"), ("Hale Dinç", "15398")]


def igne_cumlesi(ad, no):
    return f"{ad} adlı müşterinin sipariş numarası {no} olarak kaydedildi."


def kolay_sor(hedef_token, konum, i):
    """Kolay iğne: soruyla aynı kelimeleri taşıyan tek cümle."""
    ad, no = IGNELER[i]
    cumleler = saman(max(4, int(hedef_token * KARAKTER_BASINA / 62)), i)
    cumleler.insert(int(len(cumleler) * konum), igne_cumlesi(ad, no))
    c = sor([{"role": "user", "content": "<kayitlar>\\n" + " ".join(cumleler) + "\\n</kayitlar>\\n\\n"
                                         f"{ad} adlı müşterinin sipariş numarası nedir? Yalnızca numarayı yaz."}],
            num_ctx=pencere_sec(hedef_token))
    return (no in c["cevap"]), c


def igne_kur(hedef_token, konum, i):
    """İki adımlı iğne: cevap iki ayrı cümlenin birleştirilmesini gerektirir.
    'Siparişi kim hazırladı?' ve 'o kişinin dahili telefonu' cümleleri konum (0–1) çevresine konur;
    başka iki çalışanın dahili telefonu samanlığa rastgele serpilir."""
    r = random.Random(300 + i)
    musteri, calisan = IGNELER[i][0], IGNELER[(i + 1) % 5][0]
    no = str(r.randrange(1000, 9999))
    cumleler = saman(max(4, int(hedef_token * KARAKTER_BASINA / 62)), i)
    for k in (2, 3):
        cumleler.insert(r.randrange(len(cumleler)),
                        f"{IGNELER[(i + k) % 5][0]} adlı çalışanın dahili telefonu {r.randrange(1000, 9999)}.")
    yer = int(len(cumleler) * konum)
    cumleler.insert(yer, f"{musteri} adlı müşterinin siparişini {calisan} hazırladı.")
    cumleler.insert(min(len(cumleler), yer + 6), f"{calisan} adlı çalışanın dahili telefonu {no}.")
    soru = f"{musteri} adlı müşterinin siparişini hazırlayan kişinin dahili telefonu kaç? Yalnızca numarayı yaz."
    return " ".join(cumleler), soru, no


def igne_sor(hedef_token, konum, i):
    metin, soru, no = igne_kur(hedef_token, konum, i)
    c = sor([{"role": "user", "content": f"<kayitlar>\\n{metin}\\n</kayitlar>\\n\\n{soru}"}],
            num_ctx=pencere_sec(hedef_token))
    return (no in c["cevap"]), c
'''

KALIBRE = '''
# Kalibrasyon: bu modelde bir token kaç karakter ediyor? (Türkçe için H2'de ölçmüştünüz.)
ornek = " ".join(saman(60))
c = sor([{"role": "user", "content": ornek + "\\n\\nYalnızca 'tamam' yaz."}], num_ctx=4096)
KARAKTER_BASINA = len(ornek) / max(1, c["okunan"])
print(f"{len(ornek)} karakter → {c['okunan']} token  ·  1 token ≈ {KARAKTER_BASINA:.2f} karakter")


def pencere_sec(hedef_token):
    """İstenen metin + soru + cevap sığsın diye pay bırakılmış pencere."""
    return int(hedef_token * 1.15) + 512
'''

TUZAK = '''
# Pencere deneyi: metnin BAŞINA bir kod, SONUNA başka bir kod koyuyoruz ve ikisini de soruyoruz.
govde = " ".join(saman(900, tohum=7))                      # yaklaşık 19 bin token
soru = [{"role": "user", "content": f"<metin>\\nBAŞ KODU: LEYLEK-31. {govde} SON KODU: PAPATYA-84.\\n</metin>\\n\\n"
                                    "Metindeki BAŞ KODU ve SON KODU nedir? Metni tekrar etme; yalnızca iki kodu yaz."}]
YEDEK_MODEL = "qwen3.5:2b-q8_0"     # pencere ayarına uyan sürüm (Apple Silicon'daki MLX sürümü uymuyor)


def pencere_deneyi(model):
    okunanlar = []
    for ad, ctx in [("varsayılan pencere", None), ("num_ctx = 4096", 4096), ("num_ctx = 32768", 32768)]:
        c = sor(soru, num_ctx=ctx, model=model)
        bas, son = "LEYLEK-31" in c["cevap"], "PAPATYA-84" in c["cevap"]
        print(f"{ad:20} okunan {c['okunan']:6} token · baş kodu {'✓' if bas else '✕'} · son kodu {'✓' if son else '✕'} · {c['saniye']:.1f} sn")
        print("   cevap:", c["cevap"].strip().replace("\\n", " ")[:110])
        okunanlar.append(c["okunan"])
    return okunanlar


print("Model:", MODEL)
okunan = pencere_deneyi(MODEL)
if okunan[1] > 4096:
    print(f"\\n⚠ Pencereyi 4.096'ya sabitledik ama model {okunan[1]} token okudu: Bu sürüm pencere ayarını yok sayıyor")
    print(f"  (Apple Silicon'da MLX ile çalışan sürümlerde böyle). Aynı deney {YEDEK_MODEL} ile:\\n")
    try:
        pencere_deneyi(YEDEK_MODEL)
    except RuntimeError as hata:
        print("  Bu sürüm makinenizde yok. Terminalde:  ollama pull", YEDEK_MODEL, " — sonra bu hücreyi yeniden çalıştırın.")
        print("  (", str(hata)[:120], ")")
'''

SOHBET = '''
# 15 turluk sohbet: ilk turda müşteri numarası söylenir, sonra 13 tur ilgisiz ve UZUN araç çıktısı gelir.
def sohbet_kur(no, tohum=0):
    m = [{"role": "system", "content": "Bir mağazanın destek asistanısın. Kısa ve net cevap ver."},
         {"role": "user", "content": f"Merhaba. Bu arada müşteri numaram {no}, lazım olur."},
         {"role": "assistant", "content": "Not aldım. Nasıl yardımcı olabilirim?"}]
    for i in range(13):
        m.append({"role": "user", "content": f"{i + 1}. şubenin haftalık kayıtlarını getirir misin?"})
        m.append({"role": "assistant", "content": "Kayıtlar: " + " ".join(saman(22, tohum * 100 + i))})
    m.append({"role": "user", "content": "Teşekkürler. Son bir şey: benim müşteri numaram neydi? Yalnızca numarayı yaz."})
    return m


def tam_gecmis(m):
    return m


def son_alti(m):
    """Pencere kırpma: sistem mesajı + yalnızca son 6 mesaj."""
    return [m[0]] + m[-6:]


def cikti_kirp(m, sinir=160):
    """Sabit boyutta kırpma: bütün mesajlar kalır, uzun asistan çıktıları ilk 160 karaktere iner."""
    return [dict(x, content=x["content"][:sinir] + " […kırpıldı]") if x["role"] == "assistant" and len(x["content"]) > sinir else x
            for x in m]


def ozetle(m):
    """Özetleme: son 4 mesaj aynen kalır, öncesi modele özetletilir (ek bir istek harcar)."""
    eski = "\\n".join(f"{x['role']}: {x['content']}" for x in m[1:-4])
    oz = sor([{"role": "user", "content": "Aşağıdaki konuşmayı en fazla 4 cümleyle özetle:\\n\\n" + eski}], num_ctx=PENCERE_3)
    return [m[0], {"role": "user", "content": "Önceki konuşmanın özeti: " + oz["cevap"].strip()}] + m[-4:]


KOLLAR = [("tam geçmiş", tam_gecmis), ("son 6 mesaj", son_alti), ("çıktıları kırp", cikti_kirp), ("özetle", ozetle)]
STRATEJI = {}      # kol adı -> (hatırlama, ortalama okunan token, ortalama saniye)


def strateji_olc(numaralar):
    for ad, kol in KOLLAR:
        dogru, okunan, sure = 0, 0, 0.0
        for i, no in enumerate(numaralar):
            t0 = time.perf_counter()
            c = sor(kol(sohbet_kur(no, tohum=i)), num_ctx=PENCERE_3)
            sure += time.perf_counter() - t0
            okunan += c["okunan"]
            dogru += no in c["cevap"]
        n = len(numaralar)
        STRATEJI[ad] = (dogru, n, okunan // n, sure / n)
        print(f"{ad:16} hatırlama {dogru}/{n} · okunan ≈ {okunan // n:6} token · {sure / n:5.1f} sn/tur")
'''


# ═══════════════════════════ DEMO ═══════════════════════════
def demo():
    d = Defter()
    d.md(f"""
# Hafta 6 · Ders demoları

{UYARI}

**Ders öncesi:** `ollama pull {MODEL}` yapılmış olsun; not defterini baştan sona bir kez çalıştırın (uzun bağlamlı hücreler makineye göre dakikalar sürebilir).

| Bölüm | Slayt | Ne gösteriyor? |
|---|---|---|
| H6·1 | Künye ne diyor, Ollama ne kullanıyor? | Aynı uzun metin: varsayılan pencere ve açılmış pencere |
| H6·2 | Ortada kaybolmak | Aynı iğne başta, ortada, sonda |
| H6·3 | Sıkıştırma tartışması | Aynı sohbet, dört geçmiş stratejisi: hatırlama, token, süre |
""")
    d.kod(KURULUM)
    d.kod(SAMAN)
    d.md("""
## H6·1 · Künye ne diyor, Ollama ne kullanıyor?

Önce modelin künyesi. `context length` satırına bakın.
""")
    d.kod("print(subprocess.run(['ollama', 'show', MODEL], capture_output=True, text=True).stdout)")
    d.md("""
Şimdi deney: Metnin **başına** bir kod, **sonuna** başka bir kod koyuyoruz. `okunan` sütunu, modelin
gerçekten okuduğu token sayısı. Metin bundan uzunsa geri kalanı **sessizce atılmıştır** — hata yok, uyarı yok.

Üç satır: Ollama'nın bu makinedeki **varsayılan** penceresi, 4.096'ya **sabitlenmiş** pencere ve 32.768'e açılmış pencere.
Varsayılan satırı ölçümdür (makineye göre değişir). Model pencere ayarını yok sayıyorsa (Apple Silicon'daki MLX sürümü
böyle) hücre bunu söyler ve aynı deneyi `qwen3.5:2b-q8_0` ile yineler; kırpma orada görünür.
""")
    d.kod(TUZAK)
    d.md("""
**Sınıfa sorun:** 4.096 satırında hangi kod kayboldu? Model kaybolduğunu söyledi mi, yoksa uydurdu mu?
Tahtaya varsayılan satırının `okunan` değerini yazın. Metnin tamamı (üçüncü satırdaki sayı) okunduysa bu makinede
varsayılan pencere bu metinden büyüktür; daha küçükse Ollama'nın gerçek varsayılan penceresi o sayıdır.
""")
    d.md("## H6·2 · Konum fark eder mi?\n\nİki adımlı soru: “Siparişi kim hazırladı?” ve “o kişinin dahili telefonu” ayrı cümlelerde. Aynı iki cümle başta, ortada, sonda; samanlık aynı, 24 bin token. (Tek deneme bir şey kanıtlamaz; lab'da beşer kez ölçülecek. Hoca ölçümü, 19.12.2026, dört uzunluğun toplamı: baş 14/20, orta 14/20, son 20/20.)")
    d.kod(KALIBRE)
    d.kod('''
UZUNLUK = 24000
for konum_adi, konum in [("baş", 0.05), ("orta", 0.50), ("son", 0.95)]:
    ok, c = igne_sor(UZUNLUK, konum, 0)
    print(f"{konum_adi:5} okunan {c['okunan']:6} · {'✓' if ok else '✕'} · cevap: {c['cevap'].strip()[:60]}")
''')
    d.md("## H6·3 · Dört geçmiş stratejisi\n\nMüşteri numarası ilk turda söyleniyor; 13 tur sonra soruluyor. Hangi strateji hatırlıyor, hangisi ucuz?")
    d.kod("PENCERE_3 = 16384")
    d.kod(SOHBET)
    d.kod('strateji_olc(["77302", "40915"])')
    d.md("""
**Tahta notu:** "Son 6 mesaj" en ucuzu ama numarayı siliyor. "Çıktıları kırp" neredeyse aynı kadar ucuz ve
numara yerinde duruyor — çünkü kırpılan şey ilgisiz araç çıktısı. "Özetle" ek bir istek harcıyor ve numaranın
özete girip girmediği şansa kalıyor. Hangisinin doğru olduğu, **kritik bilginin nerede durduğuna** bağlı.
""")
    d.yaz(KOK / "hafta-06/demo.ipynb")


# ═══════════════════════════ LAB ═══════════════════════════
def lab():
    d = Defter()
    d.md(f"""
# Hafta 6 · Lab: Bağlamı ölçmek

{UYARI}

Bugün üç şey ölçeceksiniz: Ollama'nın **gerçekte** kullandığı pencere, bilginin **konumunun** etkisi ve
dört geçmiş stratejisinin **hatırlama–maliyet** dengesi.

| Adım | Süre | Ne yapacaksınız? |
|---|---|---|
| 1 · Pencere tuzağı | 10 dk | Künye ne diyor, Ollama ne kullanıyor? Fazlası nereye gidiyor? |
| 2 · Konum deneyi | 20 dk | İki adımlı soru, 3 konum × 4 uzunluk × 5 deneme |
| 3 · Geçmiş stratejileri | 20 dk | Tam geçmiş, son 6 mesaj, çıktı kırpma, özetleme |
| 4 · Karar ve teslim | 10 dk | Önce kısıtı adlandırın; `sonuclar.md` |

Toplam ~90 istek. Uzun bağlamlı istekler yavaştır: **Bir hücre çalışırken bir sonrakinin açıklamasını okuyun.**
Makineniz yavaşsa ya da belleğiniz 8 GB ise 2. adımın başındaki `HIZLI = True` satırını kullanın.
""")
    d.md("## Adım 1 · Pencere tuzağı (10 dk)\n\nÖnce kurulum ve modelin künyesi. `context length` değerini not edin.")
    d.kod(KURULUM)
    d.kod("print(subprocess.run(['ollama', 'show', MODEL], capture_output=True, text=True).stdout)")
    d.kod(SAMAN)
    d.md("""
Ollama'nın belgeleri varsayılan pencere için üç ayrı şey söylüyor (4096 · 2048 · "ekran kartı belleğine göre").
Belgeler çelişiyorsa yapılacak şey bellidir: **ölçmek.**

Aşağıdaki deney metnin başına bir kod, sonuna başka bir kod koyar ve ikisini de sorar.
`okunan`, modelin gerçekten okuduğu girdi token'ıdır. Üç satır: bu makinedeki **varsayılan** pencere,
4.096'ya **sabitlenmiş** pencere ve 32.768'e açılmış pencere.

Modeliniz pencere ayarını yok sayıyorsa (Apple Silicon'daki MLX sürümü böyle) hücre bunu söyler ve aynı deneyi
`qwen3.5:2b-q8_0` ile yineler. Bu sürüm makinenizde yoksa `ollama pull qwen3.5:2b-q8_0` (2,7 GB); indiremiyorsanız
yanınızdaki arkadaşınızın çıktısına bakın. Lab'ın kalan adımları bundan etkilenmez.
""")
    d.kod(TUZAK)
    d.md("""
**Not edin (sonuclar.md'ye gidecek):**

1. Varsayılan pencerede `okunan` kaçtı? Künyedeki `context length` ile aynı mı? Metnin tamamı okundu mu
   (üçüncü satırla karşılaştırın)?
2. 4.096 satırında `okunan` kaçtı (4.096'dan da küçük çıkabilir)? Hangi kod kayboldu: baştaki mi, sondaki mi?
   Model kaybolduğunu söyledi mi, yoksa bir şey uydurdu mu? Cevabı aynen kopyalayın.
3. `ollama ps` çıktısına bakın (aşağıdaki hücre): Yeni sürümlerde bir **CONTEXT** sütunu var; o anda yüklü
   pencereyi gösterir. Pencere değişince `SIZE` sütunu ne oldu? Hafta 5'teki ×1,2 payının "bağlam" kısmı işte bu.
4. Yanınızdaki arkadaşınızın varsayılan penceresi sizinkiyle aynı mı? Değilse makineleriniz arasındaki fark ne?
""")
    d.kod("print(subprocess.run(['ollama', 'ps'], capture_output=True, text=True).stdout)")
    d.md("""
## Adım 2 · Konum deneyi (20 dk)

İlgisiz cümlelerden oluşan bir samanlığa iki cümle gömülür: *“X adlı müşterinin siparişini Y hazırladı.”* ve
*“Y adlı çalışanın dahili telefonu 1234.”* Soru ikisini birleştirmeyi gerektirir: *“X'in siparişini hazırlayan
kişinin dahili telefonu kaç?”* Samanlıkta başka çalışanların telefonları da var.

Değişen yalnızca iki şey var: bu iki cümlenin **konumu** ve samanlığın **uzunluğu**.

Önce kalibrasyon: Bu modelde bir token kaç karakter?
""")
    d.kod(KALIBRE)
    d.md("**Tahmin edin, sonra çalıştırın:** Hangi konum en kötü çıkacak? Uzunluk arttıkça ne olacak?")
    d.kod('''
HIZLI = False          # yavaş makine ya da 8 GB bellek: True yapın (2 uzunluk × 3 deneme)
UZUNLUKLAR = [2000, 8000] if HIZLI else [2000, 8000, 16000, 32000]
DENEME = 3 if HIZLI else 5
KONUMLAR = [("baş", 0.05), ("orta", 0.50), ("son", 0.95)]
EGRI = {}              # (uzunluk, konum adı) -> doğru sayısı

for uzunluk in UZUNLUKLAR:
    for konum_adi, konum in KONUMLAR:
        dogru, t0 = 0, time.perf_counter()
        for i in range(DENEME):
            ok, c = igne_sor(uzunluk, konum, i)
            dogru += ok
        EGRI[(uzunluk, konum_adi)] = dogru
        print(f"{uzunluk:6} token · {konum_adi:5} → {dogru}/{DENEME}   ({time.perf_counter() - t0:.0f} sn, okunan ≈ {c['okunan']})")
''')
    d.kod('''
print(f"{'uzunluk':>8} | {'baş':>5} {'orta':>5} {'son':>5}")
for u in UZUNLUKLAR:
    print(f"{u:8} | " + " ".join(f"{EGRI[(u, k)]}/{DENEME}".rjust(5) for k, _ in KONUMLAR))
print("\\nYüzdeye çevirip V6.2 sayfasına girin: istem-muhendisligi-dersi.vercel.app/h06/ortada")
''')
    d.md("""
**Bakın:**

- Hangi konum en iyi, hangisi en kötü? 2023 makalesinde baş ve son güçlü, orta zayıftı (U). Sizin modelinizde
  yalnızca son mu güçlü? Uzunluk tabloyu değiştiriyor mu, yoksa kısa metinde de aynı fark var mı?
- Model yanılınca ne yazdı: “bilmiyorum” mu, yoksa başka bir çalışanın telefonu mu?
- `okunan` değeri hedef uzunluğa yakın mı? Değilse pencere yine sessizce kırpıyor demektir.
- 5 denemede 1 fark gürültü olabilir (Hafta 5'teki gürültü tabanınızı hatırlayın).
""")
    d.md("""
## Adım 3 · Geçmiş stratejileri (20 dk)

15 turluk bir destek sohbeti: Müşteri **ilk turda** numarasını söylüyor, araya 13 tur uzun ve ilgisiz araç
çıktısı giriyor, **son turda** numarası soruluyor. Dört kol:

| Kol | Ne yapar? |
|---|---|
| tam geçmiş | Hiçbir şeye dokunmaz |
| son 6 mesaj | Eski mesajları atar |
| çıktıları kırp | Bütün mesajlar kalır; uzun araç çıktıları ilk 160 karaktere iner |
| özetle | Eski kısmı modele özetletir (ek bir istek), son 4 mesaj aynen kalır |

**Tahmin edin:** Hangisi hatırlar? Hangisi en ucuzdur? İkisi aynı kol mu?
""")
    d.kod("PENCERE_3 = 16384      # dört kol da aynı pencereyle ölçülür")
    d.kod(SOHBET)
    d.kod('strateji_olc(["77302", "40915", "58163", "29470", "63058"] if not HIZLI else ["77302", "40915", "58163"])')
    d.md("""
**Tartışın:**

- "Son 6 mesaj" ile "çıktıları kırp" ikisi de kırpma; neden biri unutuyor, diğeri hatırlıyor?
- Özetleme kaç denemede numarayı korudu? Korumadığı denemede cevap nasıl görünüyordu — "bilmiyorum" mu dedi,
  yoksa bir numara mı uydurdu? (Derste buna **sessiz bellek kaybı** dedik.)
- Özetleme kolunun gerçek maliyeti tablodakinden yüksek: Özeti yazdırmak için ayrı bir istek harcandı.
""")
    d.md("""
## Adım 4 · Karar ve teslim (10 dk)

**Önce kısıtı adlandırın.** Sıkıştırmayı haklı çıkaran üç kısıt vardı: pencereye sığmama, maliyet/süre ve
ölçülmüş kalite düşüşü. Sizin ölçümünüzde hangisi gerçekten vardı?
""")
    d.kod('''
satir = ["# Hafta 6 · Lab sonuçları", "", f"Tarih: {date.today().isoformat()} · Model: {MODEL}", "",
         "## 1 · Pencere", "",
         "- Künyedeki context length: (yazın)",
         "- Varsayılan pencerede okunan token: (yazın)",
         "- Kaybolan kod: baştaki / sondaki — model bunu söyledi mi, uydurdu mu? (yazın)", "",
         "## 2 · Konum deneyi", "", "| Uzunluk | baş | orta | son |", "|---|---|---|---|"]
for u in UZUNLUKLAR:
    satir.append(f"| {u} | " + " | ".join(f"{EGRI[(u, k)]}/{DENEME}" for k, _ in KONUMLAR) + " |")
satir += ["", "## 3 · Geçmiş stratejileri", "", "| Kol | Hatırlama | Okunan token | Süre |", "|---|---|---|---|"]
for ad, (dg, n, tok, sn) in STRATEJI.items():
    satir.append(f"| {ad} | {dg}/{n} | {tok} | {sn:.1f} sn |")
satir += ["", "## 4 · Kararım", "",
          "(Hangi kısıt gerçekten vardı: sığmama, maliyet/süre, kalite düşüşü ya da hiçbiri? "
          "Bu sohbet için hangi kolu seçerdiniz ve neden? 3–4 cümle.)", ""]
open("sonuclar.md", "w", encoding="utf-8").write("\\n".join(satir))
print("\\n".join(satir))
''')
    d.md("**Teslim:** `hafta-06/lab.ipynb` (çıktılarıyla) ve `sonuclar.md` → GitHub deponuzda `hafta-06/`.")
    d.md("""
## İsteğe bağlı · Soru kolaylaşınca ne olur?

Aynı samanlık, aynı uzunluk; ama bu kez cevap tek cümlede ve soru o cümleyle aynı kelimeleri taşıyor:
*“X adlı müşterinin sipariş numarası 48213 olarak kaydedildi.”* → *“X adlı müşterinin sipariş numarası nedir?”*

Tahmin edin: Konum farkı yine görünecek mi?
""")
    d.kod('''
for konum_adi, konum in KONUMLAR:
    dogru = sum(kolay_sor(16000, konum, i)[0] for i in range(DENEME))
    print(f"16000 token · kolay soru · {konum_adi:5} → {dogru}/{DENEME}   (iki adımlı soru: {EGRI.get((16000, konum_adi), '-')}/{DENEME})")
''')
    d.md("""
Uzun bağlamın bedeli soruya bağlıdır: Kelimesi kelimesine eşleşen bir bilgiyi bulmak kolaydır; iki bilgiyi
birleştirmek ya da benzerleri arasından doğrusunu seçmek zordur. Kendi projenizdeki sorular hangisine benziyor?
""")
    d.yaz(KOK / "hafta-06/lab.ipynb")


demo()
lab()
