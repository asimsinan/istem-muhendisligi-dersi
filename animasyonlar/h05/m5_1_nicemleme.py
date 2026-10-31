"""M5.1 — Nicemleme (~45 sn).

Aynı ağırlıklar bf16 → q8_0 → q4_K_M ızgaralarına yuvarlanır: kutular küçülür, sayılar kabalaşır,
model boyutu düşer. Boyutlar gerçek: qwen3.5:2b, ollama.com (27.10.2026) → 4,6 / 2,7 / 1,9 GB.
Son kare: daha az bit = daha az bellek + biraz daha çok hata.

Render (proje kökünden):
  bash animasyonlar/uret.sh animasyonlar/h05/m5_1_nicemleme.py Nicemleme h05-m5.1-nicemleme
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from manim import (  # noqa: E402
    VGroup, Rectangle, Line, FadeIn, FadeOut, LaggedStart, Transform, Write,
    UP, DOWN, LEFT, RIGHT,
)
from stil import (  # noqa: E402
    DersSahnesi, yazi, kod, kart, KIRMIZI, KIRMIZI_KOYU, METIN, METIN_IKINCIL, CIZGI, KARSIT, PASIF, KART,
)

# Örnek ağırlıklar (eğitimden çıkan hâl) ve her nicemlemede yuvarlanmış karşılıkları
AGIRLIK = [0.4271, -0.1038, 0.8812, -0.6447, 0.0193, 0.5566]
ADIMLAR = [
    ("bf16", 16, 0.25, "4,6 GB"),      # (ad, bit, ızgara adımı, dosya boyutu)
    ("q8_0", 8, 0.125, "2,7 GB"),
    ("q4_K_M", 4.5, 0.25, "1,9 GB"),
]
KUTU_W, KUTU_H = 1.62, 0.78
SOL_X = -3.35


def yuvarla(x, adim):
    return round(x / adim) * adim


def deger_metni(x, bit):
    return f"{x:+.4f}" if bit >= 16 else (f"{x:+.3f}" if bit >= 8 else f"{x:+.2f}")


class Nicemleme(DersSahnesi):
    def construct(self):
        self.kunye(5, "M5.1")

        bas = yazi("Aynı ağırlıklar, daha az bit", boyut=26, renk_=METIN_IKINCIL, kalin=True).move_to([0, 3.35, 0])
        self.play(FadeIn(bas, shift=DOWN * 0.2), run_time=0.6)

        # ── Ağırlık kutuları ──
        kutular, metinler = VGroup(), VGroup()
        for i, a in enumerate(AGIRLIK):
            x = SOL_X + (i % 3) * (KUTU_W + 0.22)
            y = 1.72 - (i // 3) * (KUTU_H + 0.22)
            r = Rectangle(width=KUTU_W, height=KUTU_H, stroke_width=2, stroke_color=CIZGI,
                          fill_color=KART, fill_opacity=1).move_to([x, y, 0])
            t = kod(deger_metni(a, 16), boyut=20, renk_=METIN).move_to(r)
            kutular.add(r)
            metinler.add(t)
        self.play(LaggedStart(*[FadeIn(k, scale=0.9) for k in kutular], lag_ratio=0.08), run_time=0.9)
        self.play(LaggedStart(*[Write(t) for t in metinler], lag_ratio=0.06), run_time=0.9)

        # ── Sağda boyut çubuğu ──
        cerceve = kart(3.5, 4.5, dolgu=KART, kenar=CIZGI).move_to([3.55, 0.45, 0])
        cerceve_bas = yazi("qwen3.5:2b", boyut=19, renk_=METIN_IKINCIL).move_to([3.55, 2.35, 0])
        self.play(FadeIn(cerceve), FadeIn(cerceve_bas), run_time=0.5)

        TABAN_Y, MAKS_H = -1.5, 3.2
        cubuk = Rectangle(width=1.25, height=MAKS_H, stroke_width=0, fill_color=KARSIT, fill_opacity=1)
        cubuk.move_to([3.05, TABAN_Y + MAKS_H / 2, 0])
        boyut_t = yazi("4,6 GB", boyut=26, renk_=METIN, kalin=True).next_to(cubuk, RIGHT, buff=0.3)
        self.play(FadeIn(cubuk), FadeIn(boyut_t), run_time=0.5)

        # ── Etiket satırı (bit genişliği) ──
        etiket = kod("bf16 · 16 bit", boyut=24, renk_=KIRMIZI_KOYU).move_to([SOL_X + 1.84, 2.72, 0])
        self.play(FadeIn(etiket), run_time=0.4)
        self.wait(2.4)

        # ── Izgaraya yuvarlama ──
        for ad, bit, adim, boyut in ADIMLAR[1:]:
            # ızgara çizgileri: kabalaşan basamaklar
            izgara = VGroup(*[
                Line([SOL_X - 0.95, y, 0], [SOL_X + 2.8, y, 0], stroke_width=1, stroke_color=PASIF)
                for y in (2.12, 1.32, 0.52)
            ])
            yeni_etiket = kod(f"{ad} · {bit:g} bit", boyut=24, renk_=KIRMIZI_KOYU).move_to(etiket)
            yeni_metinler = VGroup(*[
                kod(deger_metni(yuvarla(a, adim), bit), boyut=20, renk_=METIN).move_to(metinler[i])
                for i, a in enumerate(AGIRLIK)
            ])
            oran = {"q8_0": 2.7 / 4.6, "q4_K_M": 1.9 / 4.6}[ad]
            yeni_cubuk = Rectangle(width=1.25, height=MAKS_H * oran, stroke_width=0,
                                   fill_color=KIRMIZI if ad == "q4_K_M" else KARSIT, fill_opacity=1)
            yeni_cubuk.move_to([3.05, TABAN_Y + MAKS_H * oran / 2, 0])
            yeni_boyut = yazi(boyut, boyut=26, renk_=METIN, kalin=True).next_to(yeni_cubuk, RIGHT, buff=0.3)

            self.play(Transform(etiket, yeni_etiket), run_time=0.4)
            self.play(Transform(metinler, yeni_metinler),
                      Transform(cubuk, yeni_cubuk), Transform(boyut_t, yeni_boyut), run_time=1.4)
            self.wait(3.0)

        # ── Kaybolan basamakları işaretle ──
        uyari = yazi("Yuvarlanan her basamak küçük bir hata bırakır.", boyut=21, renk_=KIRMIZI_KOYU, kalin=True)
        uyari.move_to([SOL_X + 1.84, -0.95, 0])
        self.play(FadeIn(uyari, shift=UP * 0.15), run_time=0.6)
        self.wait(3.0)

        # ── Son kare ──
        self.play(FadeOut(VGroup(bas, kutular, metinler, etiket, uyari, cerceve, cerceve_bas, cubuk, boyut_t)), run_time=0.7)
        son = VGroup(
            yazi("Daha az bit = daha az bellek + biraz daha çok hata.", boyut=30, renk_=METIN, kalin=True),
            yazi("Hangi nicemlemenin yettiğini ölçmeden bilemezsiniz.", boyut=22, renk_=KIRMIZI),
        ).arrange(DOWN, buff=0.3).move_to([0, 0.3, 0])
        self.play(FadeIn(son, shift=UP * 0.2), run_time=0.8)
        self.wait(3.0)
