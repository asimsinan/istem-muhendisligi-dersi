"""M6.1 — Bağlam bir bütçedir (~45 sn).

Bağlam penceresi bir kap: sistem istemi, araç tanımları, geçmiş, belgeler ve son mesaj
katman katman doluyor; sağdaki sayaç token'ı topluyor. Sonra ikinci tur geliyor ve
her şey yeniden gönderiliyor — geçmiş büyüyor, kap taşıyor.
Son kare: her tur, bütçeyi baştan ödersiniz.

Render (proje kökünden):
  bash animasyonlar/uret.sh animasyonlar/h06/m6_1_baglam_butce.py BaglamButce h06-m6.1-baglam-butce
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from manim import (  # noqa: E402
    VGroup, Rectangle, Line, DashedLine, FadeIn, FadeOut, Create, Write, Transform,
    UP, DOWN, LEFT, RIGHT,
)
from stil import (  # noqa: E402
    DersSahnesi, yazi, kod, kart, renk, KIRMIZI, KIRMIZI_KOYU, METIN, METIN_IKINCIL,
    CIZGI, KARSIT, PASIF, KART, NOTR_KART,
)

KOYU_USTU = renk("koyuMetin")   # koyu kırmızı zeminde okunabilir yazı

PENCERE = 8000          # token
KAT_W, TABAN_Y, YUK = 4.2, -3.2, 4.6
OLCEK = YUK / PENCERE
SOL_X = -2.5

# (etiket, token, renk)
KATMANLAR = [
    ("sistem istemi", 400, NOTR_KART),
    ("araç tanımları", 1800, NOTR_KART),
    ("geçmiş", 2400, NOTR_KART),
    ("belgeler", 2900, NOTR_KART),
    ("son mesaj", 200, KIRMIZI),
]


class BaglamButce(DersSahnesi):
    def construct(self):
        self.kunye(6, "M6.1")

        bas = yazi("Bağlam penceresi: 8.000 token", boyut=26, renk_=METIN_IKINCIL, kalin=True)
        bas.move_to([SOL_X, 3.6, 0])
        self.play(FadeIn(bas, shift=DOWN * 0.2), run_time=0.5)

        # ── Boş pencere ──
        cerceve = Rectangle(width=KAT_W, height=YUK, stroke_width=3, stroke_color=CIZGI,
                            fill_opacity=0).move_to([SOL_X, TABAN_Y + YUK / 2, 0])
        self.play(Create(cerceve), run_time=0.7)

        # ── Sayaç ──
        sayac_bas = yazi("harcanan", boyut=18, renk_=METIN_IKINCIL).move_to([3.5, 1.2, 0])
        sayac = kod("0", boyut=44, renk_=METIN).move_to([3.5, 0.55, 0])
        self.play(FadeIn(sayac_bas), FadeIn(sayac), run_time=0.4)

        # ── Katmanlar sırayla doluyor ──
        y = TABAN_Y
        toplam = 0
        kutular, etiketler = VGroup(), VGroup()
        for ad, tok, renk in KATMANLAR:
            h = tok * OLCEK
            r = Rectangle(width=KAT_W, height=h, stroke_width=2, stroke_color=CIZGI,
                          fill_color=renk, fill_opacity=1).move_to([SOL_X, y + h / 2, 0])
            if h >= 0.5:
                e = yazi(f"{ad}  ·  {tok}", boyut=18,
                         renk_=KARSIT if renk is KIRMIZI else METIN).move_to(r)
            else:   # son mesaj çok ince: dışarıdan okla gösterilir
                e = VGroup(
                    Line([SOL_X + KAT_W / 2 + 0.1, y + h / 2, 0],
                         [SOL_X + KAT_W / 2 + 0.9, y + h / 2, 0], stroke_width=2, stroke_color=KIRMIZI),
                    yazi(f"{ad} · {tok}", boyut=17, renk_=KIRMIZI, kalin=True)
                    .move_to([SOL_X + KAT_W / 2 + 2.0, y + h / 2, 0]),
                )
            toplam += tok
            yeni_sayac = kod(f"{toplam:,}".replace(",", "."), boyut=44, renk_=METIN).move_to(sayac)
            self.play(FadeIn(r, shift=UP * 0.12), FadeIn(e), Transform(sayac, yeni_sayac), run_time=0.55)
            kutular.add(r)
            etiketler.add(e)
            y += h

        self.wait(2.0)

        # ── Sorunun kendisi ne kadar küçük ──
        vurgu = yazi("Sorunuz 200 token;\npencere 7.700 token dolu.",
                     boyut=21, renk_=KIRMIZI_KOYU, kalin=True).move_to([3.3, -1.5, 0])
        self.play(FadeIn(vurgu), run_time=0.5)
        self.wait(2.6)
        self.play(FadeOut(vurgu), run_time=0.3)

        # ── İkinci tur: her şey yeniden gönderiliyor ──
        tur = yazi("2. tur", boyut=24, renk_=KIRMIZI, kalin=True).move_to([3.5, 2.2, 0])
        aciklama = yazi("Model hiçbir şey hatırlamaz:\nhepsi yeniden gönderilir.",
                        boyut=19, renk_=METIN_IKINCIL).move_to([3.4, -0.8, 0])
        self.play(FadeIn(tur, shift=DOWN * 0.1), FadeIn(aciklama), run_time=0.6)
        self.wait(1.6)

        # geçmiş büyüyor: önceki cevap + yeni soru
        EK = 2600
        gec_i = 2
        eski = kutular[gec_i]
        yeni_h = (KATMANLAR[gec_i][1] + EK) * OLCEK
        alt_y = eski.get_bottom()[1]
        buyuk = Rectangle(width=KAT_W, height=yeni_h, stroke_width=2, stroke_color=KIRMIZI,
                          fill_color=KIRMIZI_KOYU, fill_opacity=1).move_to([SOL_X, alt_y + yeni_h / 2, 0])
        buyuk_e = yazi(f"geçmiş  ·  {KATMANLAR[gec_i][1] + EK}", boyut=18, renk_=KOYU_USTU, kalin=True).move_to(buyuk)
        # üstteki katmanlar yukarı itiliyor
        kayma = yeni_h - KATMANLAR[gec_i][1] * OLCEK
        ustler = VGroup(*[kutular[i] for i in range(gec_i + 1, len(kutular))],
                        *[etiketler[i] for i in range(gec_i + 1, len(etiketler))])

        yeni_toplam = toplam + EK
        self.play(
            Transform(eski, buyuk), Transform(etiketler[gec_i], buyuk_e),
            ustler.animate.shift(UP * kayma),
            Transform(sayac, kod(f"{yeni_toplam:,}".replace(",", "."), boyut=44, renk_=KIRMIZI).move_to(sayac)),
            run_time=1.5,
        )

        # taşma çizgisi
        tasma = DashedLine([SOL_X - KAT_W / 2 - 0.35, TABAN_Y + YUK, 0],
                           [SOL_X + KAT_W / 2 + 0.35, TABAN_Y + YUK, 0],
                           stroke_width=3, color=KIRMIZI, dash_length=0.14)
        tasma_e = yazi("8.000\nsınır", boyut=17, renk_=KIRMIZI, kalin=True)
        tasma_e.move_to([SOL_X - KAT_W / 2 - 1.1, TABAN_Y + YUK, 0])
        self.play(Create(tasma), FadeIn(tasma_e), run_time=0.6)
        self.wait(3.0)

        # ── Son kare ──
        self.play(FadeOut(VGroup(bas, cerceve, kutular, etiketler, sayac, sayac_bas,
                                 tur, aciklama, tasma, tasma_e)), run_time=0.7)
        son = VGroup(
            yazi("Her tur, bütçeyi baştan ödersiniz.", boyut=32, renk_=METIN, kalin=True),
            yazi("Bağlam birikmez — her istekte yeniden kurulur ve yeniden okunur.",
                 boyut=21, renk_=KIRMIZI),
        ).arrange(DOWN, buff=0.3).move_to([0, 0.3, 0])
        self.play(FadeIn(son, shift=UP * 0.2), run_time=0.8)
        self.wait(3.0)
