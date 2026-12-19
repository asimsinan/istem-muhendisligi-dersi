"""M6.4 — Kademeli açma / just-in-time (~30 sn).

Solda yalnızca dosya adları duruyor; model birini seçiyor ve yalnızca o bölüm açılıyor.
Sağda karşılaştırma: hepsini baştan yüklemek pencereyi doldururdu.
Son kare: her şeyi değil, adresini taşıyın.

Render (proje kökünden):
  bash animasyonlar/uret.sh animasyonlar/h06/m6_4_kademeli_acma.py KademeliAcma h06-m6.4-kademeli-acma
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from manim import (  # noqa: E402
    VGroup, Rectangle, Arrow, FadeIn, FadeOut, Create, Transform, LaggedStart,
    UP, DOWN, LEFT, RIGHT,
)
from stil import (  # noqa: E402
    DersSahnesi, yazi, kod, kart, KIRMIZI, KIRMIZI_KOYU, METIN, METIN_IKINCIL,
    CIZGI, KARSIT, PASIF, KART, NOTR_KART,
)

DOSYALAR = ["sozlesme-2024.pdf", "fiyat-listesi.csv", "iade-politikasi.md",
            "kargo-sartlari.md", "sss.md", "degisiklik-gunlugu.md"]
SECILI = 2


class KademeliAcma(DersSahnesi):
    def construct(self):
        self.kunye(6, "M6.4")

        bas = yazi("Belgeleri değil, adreslerini taşıyın", boyut=26,
                   renk_=METIN_IKINCIL, kalin=True).move_to([0, 3.45, 0])
        self.play(FadeIn(bas, shift=DOWN * 0.2), run_time=0.5)

        # ── Solda: yalnızca adlar ──
        sol_b = yazi("bağlamda duran", boyut=19, renk_=METIN_IKINCIL).move_to([-4.3, 2.5, 0])
        satirlar = VGroup()
        for i, ad in enumerate(DOSYALAR):
            c = kart(4.3, 0.56, dolgu=KART, kenar=CIZGI).move_to([-4.3, 1.75 - i * 0.72, 0])
            t = kod(ad, boyut=17, renk_=METIN_IKINCIL).move_to(c)
            satirlar.add(VGroup(c, t))
        self.play(FadeIn(sol_b), LaggedStart(*[FadeIn(s, shift=RIGHT * 0.1) for s in satirlar],
                                             lag_ratio=0.08), run_time=1.1)
        sol_tok = kod("240 token", boyut=21, renk_=KARSIT).move_to([-4.3, -2.75, 0])
        self.play(FadeIn(sol_tok), run_time=0.4)
        self.wait(1.8)

        # ── Model birini seçiyor ──
        soru = yazi("“İade süresi kaç gün?”", boyut=21, renk_=METIN, kalin=True).move_to([2.2, 2.5, 0])
        self.play(FadeIn(soru), run_time=0.5)
        sec = Rectangle(width=4.4, height=0.66, stroke_width=3, stroke_color=KIRMIZI,
                        fill_opacity=0).move_to(satirlar[SECILI])
        self.play(Create(sec), run_time=0.6)

        ok = Arrow([-2.0, 1.75 - SECILI * 0.72, 0], [-0.2, 1.75 - SECILI * 0.72, 0],
                   buff=0.05, stroke_width=5, color=KIRMIZI, max_tip_length_to_length_ratio=0.18)
        self.play(Create(ok), run_time=0.5)

        # ── Yalnızca o bölüm açılıyor ──
        acilan = kart(4.6, 1.5, dolgu=NOTR_KART, kenar=KIRMIZI).move_to([2.3, 0.65, 0])
        acilan_t = VGroup(
            kod("iade-politikasi.md", boyut=16, renk_=KIRMIZI_KOYU),
            yazi("“Teslimden sonra 14 gün içinde…”", boyut=17, renk_=METIN),
        ).arrange(DOWN, buff=0.16).move_to(acilan)
        self.play(FadeIn(acilan, scale=0.92), FadeIn(acilan_t), run_time=0.8)
        ac_tok = kod("+ 320 token", boyut=20, renk_=KIRMIZI).move_to([2.3, -0.4, 0])
        self.play(FadeIn(ac_tok), run_time=0.4)
        self.wait(2.2)

        # ── Karşılaştırma: hepsini baştan yüklemek ──
        kiyas_b = yazi("hepsini baştan yüklemek", boyut=18, renk_=PASIF).move_to([2.3, -1.35, 0])
        dolu = Rectangle(width=4.6, height=0.95, stroke_width=2, stroke_color=PASIF,
                         fill_color=NOTR_KART, fill_opacity=1).move_to([2.3, -2.05, 0])
        dolu_t = kod("48.000 token", boyut=22, renk_=PASIF).move_to(dolu)
        self.play(FadeIn(kiyas_b), FadeIn(dolu), FadeIn(dolu_t), run_time=0.7)
        self.wait(2.6)

        # ── Son kare ──
        self.play(FadeOut(VGroup(bas, sol_b, satirlar, sol_tok, soru, sec, ok,
                                 acilan, acilan_t, ac_tok, kiyas_b, dolu, dolu_t)), run_time=0.7)
        son = VGroup(
            yazi("Her şeyi değil, adresini taşıyın.", boyut=32, renk_=METIN, kalin=True),
            yazi("Model neyin nerede olduğunu bilsin; gerekeni istediğinde açsın.",
                 boyut=21, renk_=KIRMIZI),
        ).arrange(DOWN, buff=0.3).move_to([0, 0.3, 0])
        self.play(FadeIn(son, shift=UP * 0.2), run_time=0.8)
        self.wait(3.0)
