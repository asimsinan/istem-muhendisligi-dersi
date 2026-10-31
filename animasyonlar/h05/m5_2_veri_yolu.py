"""M5.2 — Verinin yolculuğu (~25 sn).

Aynı istem iki yol izler: biri bilgisayarın içinde kalır, biri internete çıkıp sağlayıcıya gider.
Üçüncü kare komutları yan yana koyar: `ollama run gemma4` ile `ollama run gemma4:cloud`
arasındaki fark tek bir sonek — ama verinin yolu değişir.
Son kare: aracın adı değil, verinin yolu belirler.

Render (proje kökünden):
  bash animasyonlar/uret.sh animasyonlar/h05/m5_2_veri_yolu.py VeriYolu h05-m5.2-veri-yolu
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from manim import (  # noqa: E402
    VGroup, Line, DashedLine, Arrow, FadeIn, FadeOut, Create, Write, Transform,
    UP, DOWN, LEFT, RIGHT,
)
from stil import (  # noqa: E402
    DersSahnesi, yazi, kod, kart, KIRMIZI, KIRMIZI_KOYU, METIN, METIN_IKINCIL,
    CIZGI, KARSIT, PASIF, KART, NOTR_KART,
)

ISTEM = '"Bu yorumun duygusu ne?"'


def kutu(baslik, alt, g, y, dolgu=KART, kenar=CIZGI, konum=(0, 0)):
    """Başlıklı küçük kart: (kart, grup) döner."""
    c = kart(g, y, dolgu=dolgu, kenar=kenar)
    b = yazi(baslik, boyut=22, renk_=METIN, kalin=True)
    a = yazi(alt, boyut=16, renk_=METIN_IKINCIL)
    icerik = VGroup(b, a).arrange(DOWN, buff=0.14)
    grup = VGroup(c, icerik)
    icerik.move_to(c)
    grup.move_to([konum[0], konum[1], 0])
    return grup


class VeriYolu(DersSahnesi):
    def construct(self):
        self.kunye(5, "M5.2")

        # ── Ortak istem ──
        istem = kod(ISTEM, boyut=26, renk_=METIN).move_to([0, 3.1, 0])
        self.play(Write(istem), run_time=0.8)
        self.wait(1.2)

        # ── İki yol: üstte yerel, altta bulut ──
        bilgisayar_u = kutu("Bilgisayarınız", "ollama run gemma4", 4.0, 1.25, konum=(-3.6, 1.35))
        model_u = kutu("Model", "diskte, yerelde", 3.0, 1.25, dolgu=NOTR_KART, konum=(2.6, 1.35))

        bilgisayar_a = kutu("Bilgisayarınız", "ollama run gemma4:cloud", 4.0, 1.25, konum=(-3.6, -1.6))
        saglayici = kutu("Sağlayıcı", "başka bir şirketin sunucusu", 3.6, 1.25,
                         dolgu=NOTR_KART, kenar=KIRMIZI, konum=(3.1, -1.6))

        self.play(FadeIn(bilgisayar_u), FadeIn(bilgisayar_a), run_time=0.6)
        self.play(FadeIn(model_u), FadeIn(saglayici), run_time=0.6)

        # Yerel ok: bilgisayarın içinde kalır
        ok_u = Arrow(bilgisayar_u.get_right() + RIGHT * 0.05, model_u.get_left() + LEFT * 0.05,
                     buff=0.1, stroke_width=5, color=KARSIT, max_tip_length_to_length_ratio=0.12)
        etiket_u = yazi("veri bilgisayardan çıkmaz", boyut=17, renk_=METIN_IKINCIL).move_to([0.5, 2.35, 0])

        # Bulut oku: internet sınırını geçer
        sinir = DashedLine([0.0, -2.45, 0], [0.0, -0.78, 0], stroke_width=2, color=PASIF, dash_length=0.12)
        sinir_t = yazi("internet", boyut=15, renk_=PASIF).next_to(sinir, UP, buff=0.12)
        ok_a = Arrow(bilgisayar_a.get_right() + RIGHT * 0.05, saglayici.get_left() + LEFT * 0.05,
                     buff=0.1, stroke_width=5, color=KIRMIZI, max_tip_length_to_length_ratio=0.10)
        etiket_a = yazi("yorum sağlayıcıya gider", boyut=17, renk_=KIRMIZI_KOYU, kalin=True).move_to([0.45, -2.85, 0])

        self.play(Create(ok_u), FadeIn(etiket_u), run_time=0.8)
        self.wait(1.6)
        self.play(Create(sinir), FadeIn(sinir_t), run_time=0.4)
        self.play(Create(ok_a), FadeIn(etiket_a), run_time=0.9)
        self.wait(3.0)

        # ── Üçüncü kare: komutlar yan yana ──
        self.play(FadeOut(VGroup(istem, bilgisayar_u, model_u, bilgisayar_a, saglayici,
                                 ok_u, ok_a, etiket_u, etiket_a, sinir, sinir_t)), run_time=0.6)

        k1 = kod("ollama run gemma4", boyut=28, renk_=KARSIT)
        k2 = kod("ollama run gemma4:cloud", boyut=28, renk_=KIRMIZI)
        a1 = yazi("veri bilgisayarda kalır", boyut=19, renk_=METIN_IKINCIL)
        a2 = yazi("veri sağlayıcıya gider", boyut=19, renk_=KIRMIZI_KOYU, kalin=True)
        sol = VGroup(k1, a1).arrange(DOWN, buff=0.28).move_to([-3.3, 0.9, 0])
        sag = VGroup(k2, a2).arrange(DOWN, buff=0.28).move_to([3.3, 0.9, 0])
        ayrac = Line([0, 1.9, 0], [0, -0.2, 0], stroke_width=2, color=CIZGI)

        self.play(FadeIn(sol, shift=UP * 0.15), run_time=0.6)
        self.play(Create(ayrac), run_time=0.3)
        self.play(FadeIn(sag, shift=UP * 0.15), run_time=0.6)
        self.wait(1.4)

        fark = yazi("Fark: altı harf.", boyut=24, renk_=METIN, kalin=True).move_to([0, -1.2, 0])
        self.play(FadeIn(fark, shift=UP * 0.12), run_time=0.5)
        self.wait(3.0)

        # ── Son kare ──
        self.play(FadeOut(VGroup(sol, sag, ayrac, fark)), run_time=0.6)
        son = VGroup(
            yazi("Aracın adı değil, verinin yolu belirler.", boyut=32, renk_=METIN, kalin=True),
            yazi("“Yerel araç” kullanmak, verinin yerelde kaldığı anlamına gelmez.",
                 boyut=21, renk_=KIRMIZI),
        ).arrange(DOWN, buff=0.32).move_to([0, 0.3, 0])
        self.play(FadeIn(son, shift=UP * 0.2), run_time=0.8)
        self.wait(3.0)
