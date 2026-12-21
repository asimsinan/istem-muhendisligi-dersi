"""M5.3 — Nicemleme nasıl çalışır? (~35 sn).

Tek bir ağırlık (0,6391) sayı doğrusuna konur. 16 bitte kademeler o kadar sıktır ki
doğru kesintisiz görünür; 4 bitte yalnızca 16 kademe kalır (2⁴ = 16). Ağırlık en yakın
kademeye oturur ve artık saklanan şey değerin kendisi değil, **kademenin numarasıdır**:
12 → 1100, dört bit. Geri okurken 12 × 0,1333 − 1 = 0,600 bulunur; aradaki 0,039
nicemlemenin bedelidir.

Render (proje kökünden):
  bash animasyonlar/uret.sh animasyonlar/h05/m5_3_nicemleme_nasil.py NicemlemeNasil h05-m5.3-nicemleme-nasil
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from manim import (  # noqa: E402
    VGroup, Line, DashedLine, Dot, Rectangle, FadeIn, FadeOut, Create, Write,
    Transform, LaggedStart, UP, DOWN, LEFT, RIGHT,
)
from stil import (  # noqa: E402
    DersSahnesi, yazi, kod, kart, KIRMIZI, KIRMIZI_KOYU, METIN, METIN_IKINCIL,
    CIZGI, KARSIT, PASIF, KART, NOTR_KART,
)

AGIRLIK = 0.6391          # eğitimden çıkan ham değer
KADEME = 16               # 4 bit = 2⁴ = 16 kademe
ADIM = 2 / (KADEME - 1)   # −1 … +1 aralığı 15 eşit parçaya bölünür ≈ 0,1333
INDEKS = round((AGIRLIK + 1) / ADIM)          # 12
YUVARLANMIS = -1 + INDEKS * ADIM              # 0,600
HATA = AGIRLIK - YUVARLANMIS                  # 0,039

OLCEK = 5.0               # değer → x: v * OLCEK
DOGRU_Y = 0.15


def x_of(v):
    return v * OLCEK


class NicemlemeNasil(DersSahnesi):
    def construct(self):
        self.kunye(5, "M5.3")

        bas = yazi("Tek bir ağırlık ne hâle geliyor?", boyut=26, renk_=METIN_IKINCIL, kalin=True)
        bas.move_to([0, 3.4, 0])
        self.play(FadeIn(bas, shift=DOWN * 0.2), run_time=0.6)

        # ── Ham ağırlık ──
        deger = kod("0,6391", boyut=46, renk_=METIN).move_to([0, 2.25, 0])
        self.play(Write(deger), run_time=0.7)
        self.wait(1.4)

        # ── Sayı doğrusu ──
        dogru = Line([x_of(-1), DOGRU_Y, 0], [x_of(1), DOGRU_Y, 0], stroke_width=3, stroke_color=CIZGI)
        uc_sol = yazi("−1", boyut=20, renk_=METIN_IKINCIL).move_to([x_of(-1), DOGRU_Y - 0.55, 0])
        uc_sag = yazi("+1", boyut=20, renk_=METIN_IKINCIL).move_to([x_of(1), DOGRU_Y - 0.55, 0])
        self.play(Create(dogru), FadeIn(uc_sol), FadeIn(uc_sag), run_time=0.7)

        # ağırlığın doğrudaki yeri
        nokta = Dot([x_of(AGIRLIK), DOGRU_Y, 0], radius=0.11, color=KIRMIZI)
        ip = DashedLine([x_of(AGIRLIK), 1.95, 0], [x_of(AGIRLIK), DOGRU_Y + 0.12, 0],
                        stroke_width=2, color=PASIF, dash_length=0.1)
        self.play(Create(ip), FadeIn(nokta, scale=0.5), run_time=0.6)
        self.wait(1.2)

        # ── 16 bit: kademeler o kadar sık ki doğru kesintisiz görünür ──
        sik = VGroup(*[
            Line([x_of(-1 + i * 2 / 72), DOGRU_Y - 0.18, 0], [x_of(-1 + i * 2 / 72), DOGRU_Y + 0.18, 0],
                 stroke_width=1, stroke_color=PASIF)
            for i in range(73)
        ])
        etiket = yazi("16 bit → 65.536 kademe", boyut=24, renk_=KARSIT, kalin=True).move_to([0, -1.35, 0])
        self.play(LaggedStart(*[Create(c) for c in sik], lag_ratio=0.004), run_time=1.0)
        self.play(FadeIn(etiket), run_time=0.4)
        self.wait(2.2)

        # ── 4 bit: yalnızca 16 kademe ──
        seyrek = VGroup(*[
            Line([x_of(-1 + i * ADIM), DOGRU_Y - 0.26, 0], [x_of(-1 + i * ADIM), DOGRU_Y + 0.26, 0],
                 stroke_width=2.5, stroke_color=METIN_IKINCIL)
            for i in range(KADEME)
        ])
        numaralar = VGroup(*[
            yazi(str(i), boyut=16, renk_=PASIF).move_to([x_of(-1 + i * ADIM), DOGRU_Y - 0.58, 0])
            for i in range(KADEME)
        ])
        yeni_etiket = yazi("4 bit → 16 kademe   (2⁴ = 16)", boyut=24, renk_=KIRMIZI, kalin=True).move_to(etiket)
        self.play(FadeOut(sik), Transform(etiket, yeni_etiket), run_time=0.7)
        self.play(LaggedStart(*[Create(c) for c in seyrek], lag_ratio=0.03), run_time=0.9)
        self.play(FadeOut(uc_sol), FadeOut(uc_sag),
                  LaggedStart(*[FadeIn(n) for n in numaralar], lag_ratio=0.02), run_time=0.7)
        self.wait(2.6)

        # ── En yakın basamağa otur ──
        hedef_x = x_of(YUVARLANMIS)
        yeni_nokta = Dot([hedef_x, DOGRU_Y, 0], radius=0.13, color=KIRMIZI)
        yeni_ip = DashedLine([hedef_x, 1.95, 0], [hedef_x, DOGRU_Y + 0.14, 0],
                             stroke_width=2, color=KIRMIZI, dash_length=0.1)
        vurgu = Rectangle(width=0.52, height=1.18, stroke_width=3, stroke_color=KIRMIZI,
                          fill_opacity=0).move_to([hedef_x, DOGRU_Y - 0.28, 0])
        secili_no = yazi(str(INDEKS), boyut=18, renk_=KIRMIZI, kalin=True).move_to(numaralar[INDEKS])
        self.play(Transform(nokta, yeni_nokta), Transform(ip, yeni_ip), run_time=1.0)
        self.play(Create(vurgu), Transform(numaralar[INDEKS], secili_no), run_time=0.5)
        self.wait(1.8)

        # ── Asıl fikir: değeri değil, numarayı saklıyoruz ──
        self.play(FadeOut(etiket), run_time=0.3)
        kutu = kart(6.6, 1.5, dolgu=NOTR_KART, kenar=KIRMIZI).move_to([0, -2.05, 0])
        sakla_bas = yazi("Diske yazılan:", boyut=20, renk_=METIN_IKINCIL).move_to([-2.25, -1.72, 0])
        sakla = kod("12  →  1100", boyut=34, renk_=KIRMIZI_KOYU).move_to([-1.1, -2.28, 0])
        dort_bit = yazi("dört bit", boyut=19, renk_=METIN_IKINCIL).move_to([2.25, -2.28, 0])
        self.play(FadeIn(kutu), FadeIn(sakla_bas), run_time=0.5)
        self.play(Write(sakla), run_time=0.8)
        self.play(FadeIn(dort_bit), run_time=0.4)
        self.wait(3.0)

        # ── Bir adım ne kadar? (0,1333'ün nereden geldiği) ──
        self.play(FadeOut(VGroup(kutu, sakla_bas, sakla, dort_bit)), run_time=0.4)
        uc_sol2 = yazi("−1", boyut=20, renk_=METIN, kalin=True).move_to([x_of(-1), DOGRU_Y + 0.62, 0])
        uc_sag2 = yazi("+1", boyut=20, renk_=METIN, kalin=True).move_to([x_of(1), DOGRU_Y + 0.62, 0])
        bir_adim = Line([x_of(-1), DOGRU_Y, 0], [x_of(-1 + ADIM), DOGRU_Y, 0], stroke_width=8, stroke_color=KIRMIZI)
        adim = VGroup(
            kod("−1 ile +1 arası :  16 kademe, 15 eşit adım", boyut=25, renk_=METIN),
            kod("bir adım        :  2 ÷ 15  =  0,1333", boyut=25, renk_=KIRMIZI),
        ).arrange(DOWN, buff=0.22, aligned_edge=LEFT).move_to([0, -2.0, 0])
        self.play(FadeIn(uc_sol2), FadeIn(uc_sag2), run_time=0.4)
        self.play(FadeIn(adim[0], shift=UP * 0.1), run_time=0.45)
        self.wait(1.6)
        self.play(Create(bir_adim), FadeIn(adim[1], shift=UP * 0.1), run_time=0.6)
        self.wait(2.6)

        # ── Geri okuma ve bedel ──
        self.play(FadeOut(adim), run_time=0.4)
        geri = VGroup(
            kod("geri okuma :  −1 + 12 adım × 0,1333  =  0,600", boyut=25, renk_=METIN),
            kod("asıl değer  :  0,6391", boyut=25, renk_=METIN_IKINCIL),
            kod("fark        :  0,039", boyut=25, renk_=KIRMIZI),
        ).arrange(DOWN, buff=0.22, aligned_edge=LEFT).move_to([0, -2.1, 0])
        for satir in geri:
            self.play(FadeIn(satir, shift=UP * 0.1), run_time=0.45)
        self.wait(3.2)

        # ── Son kare ──
        self.play(FadeOut(VGroup(bas, deger, dogru, nokta, ip, seyrek, numaralar, vurgu, geri, uc_sol2, uc_sag2, bir_adim)), run_time=0.7)
        son = VGroup(
            yazi("Değeri değil, hangi kademeye düştüğünü saklıyoruz.", boyut=30, renk_=METIN, kalin=True),
            yazi("Kademe sayısı azaldıkça yer de azalır, doğruluk da.", boyut=22, renk_=KIRMIZI),
        ).arrange(DOWN, buff=0.3).move_to([0, 0.3, 0])
        self.play(FadeIn(son, shift=UP * 0.2), run_time=0.8)
        self.wait(3.0)
