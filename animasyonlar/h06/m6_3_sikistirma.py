"""M6.3 — Sıkıştırma (~30 sn).

30 mesajlık yığın tek bir özet kartına iniyor, pencere boşalıyor. Ama iki bedel
görünür kalıyor: silinen ayrıntılar soluklaşıp düşüyor ve önbellek göstergesi sıfırlanıyor.
Son kare: yer açarsınız, önbelleği ve ayrıntıyı ödersiniz.

Render (proje kökünden):
  bash animasyonlar/uret.sh animasyonlar/h06/m6_3_sikistirma.py Sikistirma h06-m6.3-sikistirma
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from manim import (  # noqa: E402
    VGroup, Rectangle, Line, FadeIn, FadeOut, Create, Transform, LaggedStart,
    UP, DOWN, LEFT, RIGHT,
)
from stil import (  # noqa: E402
    DersSahnesi, yazi, kod, kart, renk, KIRMIZI, KIRMIZI_KOYU, METIN, METIN_IKINCIL,
    CIZGI, KARSIT, PASIF, KART, NOTR_KART,
)

KOYU_USTU = renk("koyuMetin")
SOL_X = -3.6


class Sikistirma(DersSahnesi):
    def construct(self):
        self.kunye(6, "M6.3")

        bas = yazi("30 mesaj → tek özet", boyut=26, renk_=METIN_IKINCIL, kalin=True)
        bas.move_to([SOL_X, 3.4, 0])
        self.play(FadeIn(bas, shift=DOWN * 0.2), run_time=0.5)

        # ── Mesaj yığını ──
        mesajlar = VGroup()
        for i in range(15):
            w = 2.9 if i % 2 == 0 else 2.35
            x = SOL_X - 1.6 + (0 if i % 2 == 0 else 0.55)
            r = Rectangle(width=w, height=0.26, stroke_width=0,
                          fill_color=NOTR_KART if i % 2 == 0 else KART, fill_opacity=1)
            r.move_to([x + w / 2, 2.55 - i * 0.345, 0])
            mesajlar.add(r)
        self.play(LaggedStart(*[FadeIn(m, shift=LEFT * 0.1) for m in mesajlar],
                              lag_ratio=0.05), run_time=1.2)
        yigin_e = kod("7.400 token", boyut=22, renk_=METIN).move_to([SOL_X, -3.0, 0])
        self.play(FadeIn(yigin_e), run_time=0.4)

        # ── Önbellek göstergesi: dolu ──
        onb_bas = yazi("önbellek", boyut=18, renk_=METIN_IKINCIL).move_to([3.5, 2.75, 0])
        bloklar = VGroup(*[
            Rectangle(width=0.42, height=0.42, stroke_width=1.5, stroke_color=CIZGI,
                      fill_color=KARSIT, fill_opacity=1).move_to([2.35 + i * 0.52, 2.2, 0])
            for i in range(5)
        ])
        onb_d = yazi("dolu · ucuz okunur", boyut=17, renk_=KARSIT).move_to([3.5, 1.7, 0])
        self.play(FadeIn(onb_bas), LaggedStart(*[FadeIn(b) for b in bloklar], lag_ratio=0.08),
                  FadeIn(onb_d), run_time=0.8)
        self.wait(2.0)

        # ── Sıkıştır ──
        ok = yazi("sıkıştır", boyut=22, renk_=KIRMIZI, kalin=True).move_to([SOL_X, -2.4, 0])
        self.play(FadeIn(ok), run_time=0.4)

        ozet = kart(3.9, 1.25, dolgu=NOTR_KART, kenar=KIRMIZI).move_to([SOL_X, 1.9, 0])
        ozet_t = VGroup(
            yazi("özet", boyut=21, renk_=METIN, kalin=True),
            yazi("30 mesajın konusu ve kararları", boyut=15, renk_=METIN_IKINCIL),
        ).arrange(DOWN, buff=0.12).move_to(ozet)
        self.play(Transform(mesajlar, VGroup(ozet, ozet_t)), run_time=1.3)
        self.play(Transform(yigin_e, kod("900 token", boyut=22, renk_=KIRMIZI).move_to(yigin_e)),
                  run_time=0.5)
        self.wait(1.4)

        # ── Bedel 1: düşen ayrıntılar ──
        kirinti = VGroup(*[
            yazi(t, boyut=15, renk_=PASIF).move_to([SOL_X - 1.3 + i * 1.35, 0.55, 0])
            for i, t in enumerate(["tarih", "sayı", "istisna"])
        ])
        self.play(LaggedStart(*[FadeIn(k) for k in kirinti], lag_ratio=0.12), run_time=0.5)
        self.play(kirinti.animate.shift(DOWN * 1.1).set_opacity(0.0), run_time=1.1)
        kayip = yazi("ayrıntı gider", boyut=19, renk_=KIRMIZI_KOYU, kalin=True).move_to([SOL_X, 0.25, 0])
        self.play(FadeIn(kayip), run_time=0.4)

        # ── Bedel 2: önbellek sıfırlanıyor ──
        bos = VGroup(*[
            Rectangle(width=0.42, height=0.42, stroke_width=1.5, stroke_color=PASIF,
                      fill_color=KART, fill_opacity=1).move_to(b)
            for b in bloklar
        ])
        self.play(Transform(bloklar, bos),
                  Transform(onb_d, yazi("boş · tam fiyat", boyut=17, renk_=KIRMIZI, kalin=True).move_to(onb_d)),
                  run_time=1.0)
        neden = yazi("Önek değişti:\nönceki her şey yeniden okunur.", boyut=17,
                     renk_=METIN_IKINCIL).move_to([3.5, 0.75, 0])
        self.play(FadeIn(neden), run_time=0.5)
        self.wait(3.0)

        # ── Son kare ──
        self.play(FadeOut(VGroup(bas, mesajlar, yigin_e, ok, kayip, onb_bas, bloklar,
                                 onb_d, neden, kirinti)), run_time=0.7)
        son = VGroup(
            yazi("Yer açarsınız; önbelleği ve ayrıntıyı ödersiniz.", boyut=31, renk_=METIN, kalin=True),
            yazi("Sıkıştırmadan önce sorun: hangi kısıt beni buna zorluyor?", boyut=21, renk_=KIRMIZI),
        ).arrange(DOWN, buff=0.3).move_to([0, 0.3, 0])
        self.play(FadeIn(son, shift=UP * 0.2), run_time=0.8)
        self.wait(3.0)
