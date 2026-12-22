"""M8.3 — Kelime değil, anlam eşleşir (~45 sn).

Üç cümle ok (vektör) olur; açı küçükse anlam yakın. Okların yönü şematiktir (gerçek vektör 1.024 boyutlu);
benzerlik sayıları bge-m3 ile hocanın makinesinde ölçüldü (22.12.2026, demo H8·2 ve H8·5).

Render (proje kökünden):
  bash animasyonlar/uret.sh animasyonlar/h08/m8_3_anlam_uzayi.py AnlamUzayi h08-m8.3-anlam-uzayi
"""
import sys
from math import cos, sin, radians
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from manim import VGroup, Arrow, Arc, Dot, FadeIn, FadeOut, Create, GrowArrow, LaggedStart, UP, DOWN, LEFT, RIGHT  # noqa: E402
from stil import (  # noqa: E402
    DersSahnesi, yazi, kart, KIRMIZI, KIRMIZI_KOYU, KIRMIZI_ACIK, METIN, METIN_IKINCIL, CIZGI, KARSIT, PASIF, KART,
)

O = [-3.2, -2.1, 0]


def uc(aci, r=4.1):
    return [O[0] + r * cos(radians(aci)), O[1] + r * sin(radians(aci)), 0]


def vektor(aci, renk_):
    return Arrow(O, uc(aci), buff=0, stroke_width=7, color=renk_, tip_length=.25)


class AnlamUzayi(DersSahnesi):
    def construct(self):
        self.kunye(8, "M8.3")
        A, B, C = "Okulu bıraktım.", "Üniversiteden ayrıldım.", "Anahtarı masaya bıraktım."
        c = VGroup(*[yazi(t, boyut=30, renk_=r, kalin=True) for t, r in ((A, KIRMIZI_KOYU), (B, KARSIT), (C, METIN_IKINCIL))]).arrange(DOWN, buff=.55, aligned_edge=LEFT).move_to([0, 1.0, 0])
        s = yazi("Birinci cümleye hangisi daha yakın?", boyut=26, renk_=METIN).move_to([0, 2.95, 0])
        self.play(FadeIn(s), LaggedStart(*[FadeIn(x, shift=UP * .15) for x in c], lag_ratio=.3), run_time=1.6); self.wait(3.0)
        n = VGroup(yazi("Harflere bakarsanız üçüncü: “bıraktım” ikisinde de var.", boyut=25, renk_=METIN_IKINCIL),
                   yazi("Anlama bakarsanız ikinci: tek ortak kelimeleri bile yok.", boyut=25, renk_=KARSIT, kalin=True)).arrange(DOWN, buff=.25).move_to([0, -1.7, 0])
        self.play(FadeIn(n[0]), run_time=.6); self.wait(2.0); self.play(FadeIn(n[1]), run_time=.6); self.wait(2.8)
        self.play(FadeOut(VGroup(c, s, n)), run_time=.6)

        # oklar
        b1 = yazi("Gömme modeli her cümleyi bir sayı listesine, yani bir yöne çevirir.", boyut=25).move_to([0, 3.35, 0])
        va, vb, vc = vektor(62, KIRMIZI), vektor(48, KARSIT), vektor(6, PASIF)
        ea = yazi("okulu bıraktım", boyut=22, renk_=KIRMIZI_KOYU, kalin=True).next_to(uc(62), UP, buff=.12)
        eb = yazi("üniversiteden ayrıldım", boyut=22, renk_=KARSIT, kalin=True).next_to(uc(48), RIGHT, buff=.15)
        ec = yazi("anahtarı masaya bıraktım", boyut=22, renk_=METIN_IKINCIL, kalin=True).next_to(uc(6), RIGHT, buff=.15)
        sem = yazi("şematik: gerçekte 2 değil 1.024 boyut", boyut=17, renk_=PASIF).to_corner(DOWN + RIGHT, buff=.35)
        self.play(FadeIn(b1), FadeIn(sem), FadeIn(Dot(O, radius=.08, color=METIN)), run_time=.6)
        for v, e in ((va, ea), (vb, eb), (vc, ec)): self.play(GrowArrow(v), FadeIn(e), run_time=.7)
        self.wait(1.4)
        k1 = Arc(radius=1.7, start_angle=radians(48), angle=radians(14), arc_center=O, color=KARSIT, stroke_width=6)
        k2 = Arc(radius=1.1, start_angle=radians(6), angle=radians(56), arc_center=O, color=PASIF, stroke_width=6)
        t1 = yazi("küçük açı → yakın: 0,88", boyut=23, renk_=KARSIT, kalin=True).move_to([4.4, -.2, 0])
        t2 = yazi("büyük açı → uzak: 0,66", boyut=23, renk_=METIN_IKINCIL, kalin=True).move_to([4.4, -.75, 0])
        self.play(Create(k1), FadeIn(t1), run_time=.8); self.wait(1.2); self.play(Create(k2), FadeIn(t2), run_time=.8); self.wait(2.6)
        t3 = yazi("Bu ölçüye kosinüs benzerliği denir. Sayının kendisine değil, sırasına bakılır.", boyut=23).move_to([.4, -3.0, 0])
        self.play(FadeIn(t3), run_time=.5); self.wait(3.2)

        # arama
        self.play(FadeOut(VGroup(t1, t2, t3, k1, k2, b1)), va.animate.set_opacity(0), FadeOut(VGroup(ea, eb, ec)), run_time=.6)
        b2 = yazi("Arama da budur: soru da bir ok olur, en yakın parça seçilir.", boyut=25, kalin=True).move_to([0, 3.35, 0])
        sk = Arrow(O, uc(55, 3.6), buff=0, stroke_width=8, color=KIRMIZI, tip_length=.27)
        se = yazi("soru: “Sınava geç kalırsam alınır mıyım?”", boyut=22, renk_=KIRMIZI, kalin=True).next_to(uc(62), UP, buff=.1).shift(RIGHT * .1)
        self.play(FadeIn(b2), GrowArrow(sk), FadeIn(se), run_time=1.0)
        m1 = yazi("Madde 30 (sınav süresi, geç kalma) · 0,64", boyut=21, renk_=KARSIT, kalin=True).next_to(uc(48), RIGHT, buff=.2)
        m2 = yazi("Madde 33 (mazeret hakkı) · 0,56", boyut=21, renk_=METIN_IKINCIL, kalin=True).next_to(uc(6), RIGHT, buff=.15)
        hale = kart(m1.width + .3, .55, dolgu=KIRMIZI_ACIK, kenar=KIRMIZI, yaricap=.1).move_to(m1)
        self.play(FadeIn(m1), FadeIn(m2), run_time=.6); self.wait(1.0)
        self.play(FadeIn(hale), run_time=.4); self.bring_to_front(m1); self.wait(3.6)

        self.play(*[FadeOut(m) for m in self.mobjects[1:]], run_time=.7)
        son = VGroup(yazi("Kelime değil, anlam aranır.", boyut=36, kalin=True),
                     yazi("Hafta 2’de bir token’ın vektörü vardı; burada bütün bir metnin.", boyut=24, renk_=KIRMIZI)).arrange(DOWN, buff=.35)
        self.play(FadeIn(son, shift=UP * .2), run_time=.8); self.wait(3.5)
