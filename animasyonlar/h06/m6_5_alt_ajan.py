"""M6.5 — Alt ajan izolasyonu (~40 sn).

Ana ajanın penceresi temiz kalıyor: iş üç alt ajana bölünüyor, her biri kendi
penceresinde on binlerce token harcayarak keşif yapıyor ve geriye yalnızca
1–2 bin token'lık özet dönüyor.
Son kare: keşfi onlar yapar, siz sonucu alırsınız.

Render (proje kökünden):
  bash animasyonlar/uret.sh animasyonlar/h06/m6_5_alt_ajan.py AltAjan h06-m6.5-alt-ajan
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from manim import (  # noqa: E402
    VGroup, Rectangle, Arrow, Line, FadeIn, FadeOut, Create, Transform, LaggedStart,
    UP, DOWN, LEFT, RIGHT,
)
from stil import (  # noqa: E402
    DersSahnesi, yazi, kod, kart, KIRMIZI, KIRMIZI_KOYU, METIN, METIN_IKINCIL,
    CIZGI, KARSIT, PASIF, KART, NOTR_KART,
)

ALTLAR = [("fiyatlar", -4.0), ("rakipler", 0.0), ("yorumlar", 4.0)]
ALT_Y = -0.9


class AltAjan(DersSahnesi):
    def construct(self):
        self.kunye(6, "M6.5")

        bas = yazi("Keşfi alt ajanlar yapar", boyut=26, renk_=METIN_IKINCIL, kalin=True)
        bas.move_to([0, 3.45, 0])
        self.play(FadeIn(bas, shift=DOWN * 0.2), run_time=0.5)

        # ── Ana ajan ──
        ana = kart(5.4, 1.15, dolgu=KART, kenar=KIRMIZI).move_to([0, 2.35, 0])
        ana_t = VGroup(
            yazi("ana ajan", boyut=21, renk_=METIN, kalin=True),
            kod("1.200 token", boyut=16, renk_=METIN_IKINCIL),
        ).arrange(DOWN, buff=0.1).move_to(ana)
        self.play(FadeIn(ana), FadeIn(ana_t), run_time=0.6)
        self.wait(1.2)

        # ── İş bölünüyor ──
        kutular, oklar, sayaclar = VGroup(), VGroup(), []
        for ad, x in ALTLAR:
            c = kart(3.3, 1.6, dolgu=NOTR_KART, kenar=CIZGI).move_to([x, ALT_Y, 0])
            t = yazi(ad, boyut=19, renk_=METIN, kalin=True).move_to([x, ALT_Y + 0.45, 0])
            kutular.add(VGroup(c, t))
            oklar.add(Arrow([x * 0.42, 1.72, 0], [x, ALT_Y + 0.85, 0], buff=0.08,
                            stroke_width=4, color=CIZGI, max_tip_length_to_length_ratio=0.14))
        self.play(LaggedStart(*[Create(o) for o in oklar], lag_ratio=0.12), run_time=0.7)
        self.play(LaggedStart(*[FadeIn(k, scale=0.94) for k in kutular], lag_ratio=0.1), run_time=0.7)

        # ── Her biri kendi penceresinde çok token harcıyor ──
        for i, (ad, x) in enumerate(ALTLAR):
            dolgu = Rectangle(width=2.9, height=0.62, stroke_width=0,
                              fill_color=KIRMIZI, fill_opacity=0.22).move_to([x, ALT_Y - 0.3, 0])
            s = kod("38.000", boyut=19, renk_=KIRMIZI_KOYU).move_to([x, ALT_Y - 0.3, 0])
            sayaclar.append(VGroup(dolgu, s))
        self.play(LaggedStart(*[FadeIn(s) for s in sayaclar], lag_ratio=0.12), run_time=0.9)
        harca = yazi("her biri kendi penceresinde on binlerce token harcar",
                     boyut=19, renk_=METIN_IKINCIL).move_to([0, -2.15, 0])
        self.play(FadeIn(harca), run_time=0.5)
        self.wait(2.4)

        # ── Geriye yalnızca özet dönüyor ──
        donus, ozetler = VGroup(), VGroup()
        for ad, x in ALTLAR:
            donus.add(Arrow([x, ALT_Y + 0.85, 0], [x * 0.42, 1.72, 0], buff=0.08,
                            stroke_width=4, color=KIRMIZI, max_tip_length_to_length_ratio=0.14))
            o = kart(1.75, 0.5, dolgu=KART, kenar=KIRMIZI).move_to([x * 0.42, 0.95, 0])
            ot = kod("1.400", boyut=15, renk_=KIRMIZI_KOYU).move_to(o)
            ozetler.add(VGroup(o, ot))
        self.play(LaggedStart(*[Create(d) for d in donus], lag_ratio=0.12), run_time=0.8)
        self.play(LaggedStart(*[FadeIn(o, scale=0.9) for o in ozetler], lag_ratio=0.1), run_time=0.7)

        yeni_ana = VGroup(
            yazi("ana ajan", boyut=21, renk_=METIN, kalin=True),
            kod("1.200 + 4.200 token", boyut=16, renk_=KIRMIZI_KOYU),
        ).arrange(DOWN, buff=0.1).move_to(ana)
        self.play(Transform(ana_t, yeni_ana), run_time=0.7)
        kiyas = yazi("Tek pencerede yapsaydı: 115.000 token.", boyut=20,
                     renk_=KIRMIZI_KOYU, kalin=True).move_to([0, -2.75, 0])
        self.play(Transform(harca, kiyas), run_time=0.6)
        self.wait(3.0)

        # ── Son kare ──
        self.play(FadeOut(VGroup(bas, ana, ana_t, kutular, oklar, donus, ozetler,
                                 harca, *sayaclar)), run_time=0.7)
        son = VGroup(
            yazi("Keşfi onlar yapar, siz sonucu alırsınız.", boyut=32, renk_=METIN, kalin=True),
            yazi("Bedeli var: alt ajanlar toplamda daha çok token yakar ve birbirini görmez.",
                 boyut=20, renk_=KIRMIZI),
        ).arrange(DOWN, buff=0.3).move_to([0, 0.3, 0])
        self.play(FadeIn(son, shift=UP * 0.2), run_time=0.8)
        self.wait(3.0)
