"""M5.1 — Bu dosya nereden geldi? (~35 sn).

Bir model dosyasının üretim zinciri: internet ölçeğinde metin → ön eğitim → temel model →
talimat ve tercih eğitimi → sohbet modeli → GGUF'a aktarma ve nicemleme → 1,9 GB'lık dosya.
Merkezdeki dönüşüm görsel olarak gösterilir: metin satırları doğrudan sayı ızgarasına dönüşür.
Son kare, en sık yanılgıyı hedef alır: dosyanın içinde metin yoktur.

Render (proje kökünden):
  bash animasyonlar/uret.sh animasyonlar/h05/m5_1_model_nereden.py ModelNereden h05-m5.1-model-nereden
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from manim import (  # noqa: E402
    VGroup, Rectangle, Line, Arrow, FadeIn, FadeOut, Create, Write, Transform,
    LaggedStart, UP, DOWN, LEFT, RIGHT,
)
from stil import (  # noqa: E402
    DersSahnesi, yazi, kod, kart, KIRMIZI, KIRMIZI_KOYU, METIN, METIN_IKINCIL,
    CIZGI, KARSIT, PASIF, KART, NOTR_KART,
)

SAYILAR = ["0.43", "-0.10", "0.88", "-0.64", "0.02", "0.56",
           "0.19", "-0.37", "0.71", "0.05", "-0.92", "0.28"]


def metin_blogu(x, y):
    """Metin yığınını temsil eden gri satırlar."""
    satirlar = VGroup()
    for i in range(9):
        g = [2.4, 1.9, 2.2, 1.4, 2.4, 2.0, 1.1, 2.3, 1.7][i]
        satirlar.add(Line([x - 1.25, y + 0.95 - i * 0.235, 0], [x - 1.25 + g, y + 0.95 - i * 0.235, 0],
                          stroke_width=5, stroke_color=PASIF))
    return satirlar


def sayi_izgarasi(x, y):
    """Ağırlıkları temsil eden sayı ızgarası."""
    g = VGroup()
    for i, s in enumerate(SAYILAR):
        gx = x - 1.05 + (i % 3) * 1.05
        gy = y + 0.72 - (i // 3) * 0.48
        g.add(kod(s, boyut=17, renk_=METIN).move_to([gx, gy, 0]))
    return g


def asama(baslik, alt, x, y=1.05, g=3.1, h=1.2, kenar=CIZGI, dolgu=KART):
    c = kart(g, h, dolgu=dolgu, kenar=kenar)
    b = yazi(baslik, boyut=21, renk_=METIN, kalin=True)
    a = yazi(alt, boyut=14, renk_=METIN_IKINCIL)
    ic = VGroup(b, a).arrange(DOWN, buff=0.12)
    grup = VGroup(c, ic)
    ic.move_to(c)
    grup.move_to([x, y, 0])
    return grup


class ModelNereden(DersSahnesi):
    def construct(self):
        self.kunye(5, "M5.1")

        bas = yazi("qwen3.5:2b dosyası nereden geldi?", boyut=26, renk_=METIN_IKINCIL, kalin=True)
        bas.move_to([0, 3.4, 0])
        self.play(FadeIn(bas, shift=DOWN * 0.2), run_time=0.6)

        # ── 1 · Metin ──
        metin = metin_blogu(-4.3, 0.3)
        metin_et = yazi("İnternet ölçeğinde metin", boyut=19, renk_=METIN_IKINCIL).move_to([-4.3, -1.55, 0])
        self.play(LaggedStart(*[Create(s) for s in metin], lag_ratio=0.06), run_time=1.0)
        self.play(FadeIn(metin_et), run_time=0.4)
        self.wait(1.6)

        # ── 2 · Ön eğitim: metin sayılara dönüşüyor ──
        ok1 = Arrow([-2.55, 0.3, 0], [-1.35, 0.3, 0], buff=0.0, stroke_width=5, color=CIZGI,
                    max_tip_length_to_length_ratio=0.22)
        ok1_et = VGroup(
            yazi("ön eğitim", boyut=19, renk_=KIRMIZI_KOYU, kalin=True),
            yazi("sıradaki kelimeyi tahmin et", boyut=14, renk_=METIN_IKINCIL),
        ).arrange(DOWN, buff=0.1).move_to([-1.95, 1.75, 0])
        self.play(Create(ok1), FadeIn(ok1_et), run_time=0.7)

        izgara = sayi_izgarasi(0.35, 0.3)
        izgara_et = yazi("2 milyar ağırlık", boyut=19, renk_=METIN_IKINCIL).move_to([0.35, -1.55, 0])
        # Metnin bir kopyası sayılara dönüşür; sahnede kalan bu kopyadır.
        kopya = metin.copy()
        self.add(kopya)
        self.play(Transform(kopya, izgara), run_time=1.4)
        self.play(FadeIn(izgara_et), run_time=0.4)
        self.wait(2.4)

        # ── 3 · Temel model, sonra sohbet modeli ──
        self.play(FadeOut(VGroup(metin, metin_et, ok1, ok1_et, kopya, izgara_et)), run_time=0.6)

        a1 = asama("Temel model", "cümleyi sürdürür", -4.25)
        a2 = asama("Sohbet modeli", "soruya cevap verir", -0.2)
        a3 = asama("Dosya", "qwen3.5:2b · 1,9 GB", 3.85, kenar=KIRMIZI, dolgu=NOTR_KART)
        ok2 = Arrow(a1.get_right(), a2.get_left(), buff=0.12, stroke_width=5, color=CIZGI,
                    max_tip_length_to_length_ratio=0.3)
        ok3 = Arrow(a2.get_right(), a3.get_left(), buff=0.12, stroke_width=5, color=CIZGI,
                    max_tip_length_to_length_ratio=0.3)
        ok2_et = yazi("talimat ve tercih eğitimi", boyut=15, renk_=KIRMIZI_KOYU, kalin=True).move_to([-2.2, 2.15, 0])
        ok3_et = yazi("GGUF'a aktar + nicemle", boyut=15, renk_=KIRMIZI_KOYU, kalin=True).move_to([1.85, 2.15, 0])

        self.play(FadeIn(a1), run_time=0.5)
        self.wait(1.3)
        self.play(Create(ok2), FadeIn(ok2_et), run_time=0.5)
        self.play(FadeIn(a2), run_time=0.5)
        self.wait(1.8)
        self.play(Create(ok3), FadeIn(ok3_et), run_time=0.5)
        self.play(FadeIn(a3), run_time=0.5)
        self.wait(2.2)

        # ── 4 · İndirdiğiniz yer ──
        indir = yazi("ollama pull bu son kutuyu indirir.", boyut=22, renk_=METIN, kalin=True)
        indir.move_to([0, -0.9, 0])
        alt_not = yazi("Eğitim sizin bilgisayarınızda olmaz; aylar süren kısım bitmiştir.",
                       boyut=18, renk_=METIN_IKINCIL).move_to([0, -1.45, 0])
        self.play(FadeIn(indir, shift=UP * 0.12), run_time=0.5)
        self.play(FadeIn(alt_not), run_time=0.4)
        self.wait(2.8)

        # ── Son kare ──
        self.play(FadeOut(VGroup(bas, a1, a2, a3, ok2, ok3, ok2_et, ok3_et, indir, alt_not)), run_time=0.7)
        son = VGroup(
            yazi("Dosyanın içinde metin yok.", boyut=32, renk_=METIN, kalin=True),
            yazi("Metinden öğrenilmiş sayılar var.", boyut=32, renk_=KIRMIZI, kalin=True),
            yazi("Model hiçbir cümleyi saklamaz; hepsini ağırlıklara sıkıştırmıştır.",
                 boyut=20, renk_=METIN_IKINCIL),
        ).arrange(DOWN, buff=0.26).move_to([0, 0.25, 0])
        self.play(FadeIn(son, shift=UP * 0.2), run_time=0.8)
        self.wait(3.0)
