"""M6.2 — Ortada kaybolmak (~40 sn).

Uzun bağlam şeridi boyunca dikkat eşit dağılmıyor: baş ve son parlak, orta sönük.
Aynı iğne üç konuma taşınıyor ve doğruluk U çiziyor. Sonra şerit uzuyor, eğrinin
tamamı aşağı kayıyor. Sayılar Liu vd. 2023'ün bulgusuna dayanır (ortada %20'den
fazla düşüş); kesin yüzdeler yerine şekil gösterilir.

Render (proje kökünden):
  bash animasyonlar/uret.sh animasyonlar/h06/m6_2_ortada_kaybolmak.py OrtadaKaybolmak h06-m6.2-ortada-kaybolmak
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from manim import (  # noqa: E402
    VGroup, Rectangle, Line, DashedLine, Dot, FadeIn, FadeOut, Create, Write,
    Transform, LaggedStart, UP, DOWN, LEFT, RIGHT,
)
from stil import (  # noqa: E402
    DersSahnesi, yazi, kod, kart, KIRMIZI, KIRMIZI_KOYU, METIN, METIN_IKINCIL,
    CIZGI, KARSIT, PASIF, KART, NOTR_KART,
)

SERIT_Y = 1.9
SOL, SAG = -5.6, 5.6
N = 34                      # şeridi oluşturan parça sayısı
EKSEN_Y, EKSEN_H = -2.5, 2.0


def ubiçim(t):
    """0..1 konumu için dikkat şiddeti: uçlarda yüksek, ortada düşük."""
    return 0.25 + 0.75 * (2 * t - 1) ** 2


class OrtadaKaybolmak(DersSahnesi):
    def construct(self):
        self.kunye(6, "M6.2")

        bas = yazi("Model bağlamı baştan sona eşit okumaz", boyut=26,
                   renk_=METIN_IKINCIL, kalin=True).move_to([0, 3.45, 0])
        self.play(FadeIn(bas, shift=DOWN * 0.2), run_time=0.6)

        # ── Bağlam şeridi: dikkat ısısı ──
        gen = (SAG - SOL) / N
        parcalar = VGroup()
        for i in range(N):
            t = (i + 0.5) / N
            p = Rectangle(width=gen * 0.92, height=0.62, stroke_width=0,
                          fill_color=KIRMIZI, fill_opacity=0.12 + 0.68 * ubiçim(t))
            p.move_to([SOL + gen * (i + 0.5), SERIT_Y, 0])
            parcalar.add(p)
        self.play(LaggedStart(*[FadeIn(p) for p in parcalar], lag_ratio=0.015), run_time=1.1)

        uc_sol = yazi("baş", boyut=18, renk_=METIN_IKINCIL).move_to([SOL + 0.3, SERIT_Y + 0.65, 0])
        uc_sag = yazi("son", boyut=18, renk_=METIN_IKINCIL).move_to([SAG - 0.3, SERIT_Y + 0.65, 0])
        orta_e = yazi("orta", boyut=18, renk_=PASIF).move_to([0, SERIT_Y + 0.65, 0])
        self.play(FadeIn(uc_sol), FadeIn(orta_e), FadeIn(uc_sag), run_time=0.5)
        self.wait(1.8)

        # ── Eksen ──
        eksen = Line([SOL, EKSEN_Y, 0], [SAG, EKSEN_Y, 0], stroke_width=2, stroke_color=CIZGI)
        dikey = Line([SOL, EKSEN_Y, 0], [SOL, EKSEN_Y + EKSEN_H, 0], stroke_width=2, stroke_color=CIZGI)
        dog_e = yazi("doğruluk", boyut=17, renk_=METIN_IKINCIL).rotate(1.5708)
        dog_e.next_to(dikey, LEFT, buff=0.18)
        self.play(Create(eksen), Create(dikey), FadeIn(dog_e), run_time=0.6)

        # ── İğneyi üç konuma koy ──
        KONUM = [(0.06, "baş"), (0.5, "orta"), (0.94, "son")]
        noktalar = []
        igne = None
        for t, ad in KONUM:
            x = SOL + (SAG - SOL) * t
            y = EKSEN_Y + EKSEN_H * (0.30 + 0.62 * ubiçim(t))
            yeni_igne = Rectangle(width=gen * 1.0, height=0.62, stroke_width=3,
                                  stroke_color=KIRMIZI_KOYU, fill_opacity=0).move_to([x, SERIT_Y, 0])
            if igne is None:
                igne = yeni_igne
                self.play(Create(igne), run_time=0.5)
            else:
                self.play(Transform(igne, yeni_igne), run_time=0.8)
            d = Dot([x, y, 0], radius=0.11, color=KIRMIZI)
            baglanti = DashedLine([x, SERIT_Y - 0.35, 0], [x, y + 0.12, 0],
                                  stroke_width=1.5, color=PASIF, dash_length=0.1)
            self.play(Create(baglanti), FadeIn(d, scale=0.6), run_time=0.5)
            noktalar.append((x, y, d, baglanti))
            self.wait(0.9)

        # eğriyi çiz
        egri = VGroup(*[
            Line([noktalar[i][0], noktalar[i][1], 0], [noktalar[i + 1][0], noktalar[i + 1][1], 0],
                 stroke_width=4, stroke_color=KIRMIZI)
            for i in range(len(noktalar) - 1)
        ])
        self.play(Create(egri), run_time=0.8)
        u_e = yazi("U eğrisi", boyut=22, renk_=KIRMIZI, kalin=True).move_to([0, EKSEN_Y + 0.42, 0])
        dusus = yazi("ortada %20'den fazla düşüş", boyut=18, renk_=KIRMIZI_KOYU).move_to([0, EKSEN_Y + 0.02, 0])
        self.play(FadeIn(u_e), run_time=0.4)
        self.play(FadeIn(dusus), run_time=0.4)
        self.wait(2.8)

        # ── Bağlam uzayınca eğrinin tamamı düşüyor ──
        uzun_e = yazi("bağlam uzadıkça", boyut=20, renk_=KIRMIZI, kalin=True).move_to([SAG - 1.4, SERIT_Y - 1.0, 0])
        dusuk_noktalar = [(x, EKSEN_Y + (y - EKSEN_Y) * 0.52) for x, y, _, _ in noktalar]
        dusuk_egri = VGroup(*[
            Line([dusuk_noktalar[i][0], dusuk_noktalar[i][1], 0],
                 [dusuk_noktalar[i + 1][0], dusuk_noktalar[i + 1][1], 0],
                 stroke_width=4, stroke_color=PASIF)
            for i in range(len(dusuk_noktalar) - 1)
        ])
        dusuk_d = VGroup(*[Dot([x, y, 0], radius=0.1, color=PASIF) for x, y in dusuk_noktalar])
        soluk = VGroup(*[p.copy().set_opacity(p.get_fill_opacity() * 0.45) for p in parcalar])
        self.play(FadeIn(uzun_e), FadeOut(u_e), FadeOut(dusus), run_time=0.5)
        self.play(Transform(parcalar, soluk), Create(dusuk_egri),
                  LaggedStart(*[FadeIn(d) for d in dusuk_d], lag_ratio=0.1), run_time=1.3)
        asagi_e = yazi("aynı eğri, baştan sona daha aşağıda", boyut=19, renk_=METIN_IKINCIL)
        asagi_e.move_to([0, EKSEN_Y + 0.3, 0])
        self.play(FadeIn(asagi_e), run_time=0.4)
        self.wait(3.0)

        # ── Son kare ──
        hepsi = VGroup(bas, parcalar, uc_sol, uc_sag, orta_e, eksen, dikey, dog_e, igne,
                       egri, u_e, dusus, uzun_e, dusuk_egri, dusuk_d, asagi_e,
                       *[d for _, _, d, _ in noktalar], *[b for _, _, _, b in noktalar])
        self.play(FadeOut(hepsi), run_time=0.7)
        son = VGroup(
            yazi("Daha çok bağlam, daha çok bilgi demek değil.", boyut=32, renk_=METIN, kalin=True),
            yazi("Kritik bilgiyi ortaya gömmeyin; başa ya da sona koyun.", boyut=21, renk_=KIRMIZI),
        ).arrange(DOWN, buff=0.3).move_to([0, 0.3, 0])
        self.play(FadeIn(son, shift=UP * 0.2), run_time=0.8)
        self.wait(3.0)
