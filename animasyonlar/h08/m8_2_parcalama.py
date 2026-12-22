"""M8.2 — Aynı madde, üç bölme (~45 sn).

Metin gerçek: SDÜ Lisans Yönetmeliği Madde 26, beşinci fıkra. Sabit 800 karakterlik dilim bu cümleyi
gerçekten tam burada kesiyor ("…olan öğrenciler için ▌ ders yükü en fazla 50…"); bkz. hafta-08/lab.ipynb.

Render (proje kökünden):
  bash animasyonlar/uret.sh animasyonlar/h08/m8_2_parcalama.py Parcalama h08-m8.2-parcalama
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from manim import VGroup, DashedLine, FadeIn, FadeOut, Create, ReplacementTransform, UP, DOWN, LEFT, RIGHT  # noqa: E402
from stil import (  # noqa: E402
    DersSahnesi, yazi, kart, KIRMIZI, KIRMIZI_KOYU, KIRMIZI_ACIK, METIN, METIN_IKINCIL, CIZGI, KARSIT, PASIF, KART, NOTR_KART,
)

SATIR = ["MADDE 26 · Ders yükü ve ders alma",
         "a) GNO’su 1,99 ve daha az olan … en fazla 30 AKTS",
         "b) GNO’su 2,00–2,99 arasında olan … en fazla 40 AKTS",
         "c) GNO’su 3,00 ve üzerinde olan öğrenciler için",
         "ders yükü en fazla 50 AKTS kredisidir.",
         "(6) Yıllık derslerin olduğu programlara …"]


def kutu(satirlar, g=8.6, kenar=CIZGI, dolgu=KART, vurgu=(), b=22):
    t = VGroup(*[yazi(s, boyut=b, renk_=KIRMIZI_KOYU if s in vurgu else METIN, kalin=s in vurgu or s.startswith("MADDE")) for s in satirlar])
    t.arrange(DOWN, buff=.16, aligned_edge=LEFT)
    k = kart(g, t.height + .42, dolgu=dolgu, kenar=kenar, kalinlik=3)
    t.move_to(k).align_to(k, LEFT).shift(RIGHT * .3)
    return VGroup(k, t)


class Parcalama(DersSahnesi):
    def construct(self):
        self.kunye(8, "M8.2")
        soru = VGroup(yazi("Soru:", boyut=24, renk_=METIN_IKINCIL), yazi("“Ortalamam 3,20. En fazla kaç AKTS alabilirim?”", boyut=26, kalin=True)).arrange(RIGHT, buff=.2).move_to([0, 3.35, 0])
        metin = kutu(SATIR, vurgu=SATIR[3:5]).move_to([-1.9, .55, 0])
        n0 = yazi("Cevap iki satırda: koşul ve sınır.", boyut=24, renk_=METIN_IKINCIL).move_to([0, -2.6, 0])
        self.play(FadeIn(soru), FadeIn(metin), run_time=.9); self.play(FadeIn(n0), run_time=.5); self.wait(3.2)

        # 1) sabit boyut
        ad = yazi("1 · Sabit boyut", boyut=26, renk_=KIRMIZI, kalin=True).move_to([4.75, 2.1, 0])
        y = (metin[1][3].get_bottom()[1] + metin[1][4].get_top()[1]) / 2
        kes = DashedLine([-6.5, y, 0], [2.7, y, 0], stroke_color=KIRMIZI, stroke_width=5)
        self.play(FadeIn(ad), Create(kes), FadeOut(n0), run_time=.9); self.wait(1.0)
        p1 = kutu(SATIR[:4], vurgu=[SATIR[3]]).move_to([-1.9, 1.2, 0]); p2 = kutu(SATIR[4:], vurgu=[SATIR[4]]).move_to([-1.9, -1.2, 0])
        self.play(FadeOut(kes), ReplacementTransform(metin, VGroup(p1, p2)), run_time=1.0)
        y1 = VGroup(yazi("koşul var,", boyut=22), yazi("sınır yok", boyut=22, renk_=KIRMIZI, kalin=True)).arrange(DOWN, buff=.08).move_to([4.75, 1.0, 0])
        y2 = VGroup(yazi("sınır var,", boyut=22), yazi("kimin için? belli değil", boyut=22, renk_=KIRMIZI, kalin=True)).arrange(DOWN, buff=.08).move_to([4.75, -1.2, 0])
        n1 = yazi("Hiçbir parça soruyu tek başına cevaplayamıyor.", boyut=25, kalin=True).move_to([0, -2.75, 0])
        self.play(FadeIn(y1), FadeIn(y2), run_time=.6); self.play(FadeIn(n1), run_time=.5); self.wait(4.0)

        # 2) örtüşme
        ad2 = yazi("2 · Örtüşme", boyut=26, renk_=KIRMIZI, kalin=True).move_to(ad)
        q1 = kutu(SATIR[:4], vurgu=[SATIR[3]]).move_to([-1.9, 1.35, 0]); q2 = kutu(SATIR[3:], vurgu=SATIR[3:5]).move_to([-1.9, -1.15, 0])
        self.play(FadeOut(VGroup(y1, y2, n1)), ReplacementTransform(ad, ad2), ReplacementTransform(p1, q1), ReplacementTransform(p2, q2), run_time=1.0)
        self.play(q1[1][3].animate.set_color(KARSIT), q2[1][0].animate.set_color(KARSIT), run_time=.5)
        y3 = VGroup(yazi("bu satır iki parçada", boyut=22, renk_=KARSIT, kalin=True), yazi("ikinci parça artık yeterli", boyut=22)).arrange(DOWN, buff=.1).move_to([4.75, -1.1, 0])
        n2 = yazi("Sınırdaki bilgi kurtuldu; karşılığında metin iki kez saklanıyor.", boyut=25, kalin=True).move_to([0, -2.85, 0])
        self.play(FadeIn(y3), FadeIn(n2), run_time=.7); self.wait(4.4)

        # 3) yapıya duyarlı
        ad3 = yazi("3 · Yapıya duyarlı", boyut=26, renk_=KIRMIZI, kalin=True).move_to(ad)
        r1 = kutu(SATIR, vurgu=SATIR[3:5], kenar=KARSIT).move_to([-1.9, .55, 0])
        self.play(FadeOut(VGroup(y3, n2)), ReplacementTransform(ad2, ad3), ReplacementTransform(VGroup(q1, q2), r1), run_time=1.0)
        y4 = VGroup(yazi("madde bütün,", boyut=22), yazi("başlığı da yanında", boyut=22, renk_=KARSIT, kalin=True)).arrange(DOWN, buff=.08).move_to([4.75, .5, 0])
        n3 = yazi("Belgenin kendi sınırlarından böler: madde, başlık, paragraf.", boyut=25, kalin=True).move_to([0, -2.6, 0])
        self.play(FadeIn(y4), FadeIn(n3), run_time=.7); self.wait(4.2)

        self.play(*[FadeOut(m) for m in self.mobjects[1:]], run_time=.7)
        son = VGroup(yazi("İkiye bölünen kural, modeli yanıltabilir.", boyut=34, kalin=True),
                     yazi("Hangi bölmenin sizin belgenizde iyi olduğunu ölçerek bulursunuz.", boyut=25, renk_=KIRMIZI)).arrange(DOWN, buff=.35)
        self.play(FadeIn(son, shift=UP * .2), run_time=.8); self.wait(3.5)
