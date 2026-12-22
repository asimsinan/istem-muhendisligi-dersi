"""M8.1 — RAG hattı uçtan uca (~50 sn). Haftanın imza görseli.

Üst şerit (bir kez, önceden): belge → parçalar → vektörler → depo.
Alt şerit (her soruda): soru → vektör → en yakın üç parça → istem → kaynaklı cevap.
Soru ve cevap SDÜ lisans yönetmeliği Madde 30'dan; vektör sayıları temsilidir.

Render (proje kökünden):
  bash animasyonlar/uret.sh animasyonlar/h08/m8_1_rag_hatti.py RagHatti h08-m8.1-rag-hatti
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from manim import (  # noqa: E402
    VGroup, Line, Arrow, FadeIn, FadeOut, Create, LaggedStart, TransformFromCopy, UP, DOWN, LEFT, RIGHT,
)
from stil import (  # noqa: E402
    DersSahnesi, yazi, kod, kart, KIRMIZI, KIRMIZI_KOYU, KIRMIZI_ACIK, METIN, METIN_IKINCIL, CIZGI, KARSIT, PASIF, KART, NOTR_KART,
)

UST, ALT = 1.55, -1.75


def belge(renk_=CIZGI, g=1.25, y=1.7):
    k = kart(g, y, kenar=renk_)
    s = VGroup(*[Line([-g * .34, 0, 0], [g * (.34 if i % 3 else .12), 0, 0], stroke_color=PASIF, stroke_width=3) for i in range(6)])
    s.arrange(DOWN, buff=0.17, aligned_edge=LEFT).move_to(k)
    return VGroup(k, s)


def dilim(renk_=CIZGI, dolgu=KART, g=1.15, y=0.3):
    k = kart(g, y, dolgu=dolgu, kenar=renk_, yaricap=0.07)
    return VGroup(k, Line([-g * .36, 0, 0], [g * .3, 0, 0], stroke_color=PASIF if dolgu == KART else KIRMIZI, stroke_width=3).move_to(k))


def ok(a, b, renk_=METIN_IKINCIL):
    return Arrow([a, 0, 0], [b, 0, 0], buff=0, stroke_width=4, color=renk_, tip_length=0.18)


class RagHatti(DersSahnesi):
    def construct(self):
        self.kunye(8, "M8.1")
        # ── Üst şerit: hazırlık ──
        e1 = VGroup(yazi("BİR KEZ, ÖNCEDEN", boyut=20, renk_=KARSIT, kalin=True)).move_to([-5.45, 3.35, 0])
        b = belge().move_to([-5.9, UST, 0]); bt = yazi("belge", boyut=20, renk_=METIN_IKINCIL).next_to(b, DOWN, buff=0.15)
        self.play(FadeIn(e1), FadeIn(b), FadeIn(bt), run_time=0.8); self.wait(0.8)

        parca = VGroup(*[dilim() for _ in range(5)]).arrange(DOWN, buff=0.09).move_to([-3.0, UST, 0])
        o1 = ok(-5.1, -3.8).set_y(UST); pt = yazi("1 · parçala", boyut=20, renk_=METIN).next_to(parca, DOWN, buff=0.15)
        self.play(Create(o1), LaggedStart(*[FadeIn(p, shift=RIGHT * .4) for p in parca], lag_ratio=.12), FadeIn(pt), run_time=1.3); self.wait(1.4)

        sayi = ["0,21 −0,4 …", "0,07 0,52 …", "−0,3 0,18 …", "0,44 0,02 …", "0,11 −0,1 …"]
        vek = VGroup(*[VGroup(kart(1.75, 0.3, dolgu=NOTR_KART, yaricap=0.07), kod(s, boyut=14, renk_=METIN_IKINCIL)) for s in sayi])
        for v, p in zip(vek, parca): v.move_to([0.35, p.get_y(), 0]); v[1].move_to(v[0])
        o2 = ok(-2.25, -0.7).set_y(UST); vt = yazi("2 · göm", boyut=20, renk_=METIN).next_to(vek, DOWN, buff=0.15)
        self.play(Create(o2), LaggedStart(*[TransformFromCopy(p, v) for p, v in zip(parca, vek)], lag_ratio=.1), FadeIn(vt), run_time=1.4); self.wait(1.4)

        depo = kart(2.9, 1.95, dolgu=KART, kenar=KARSIT, kalinlik=3).move_to([4.55, UST, 0])
        icerik = VGroup(*[dilim(g=0.72, y=0.3) for _ in range(9)]).arrange_in_grid(3, 3, buff=0.13).move_to(depo)
        o3 = ok(1.4, 2.95).set_y(UST); dt = yazi("3 · sakla (vektör veritabanı)", boyut=20, renk_=METIN).next_to(depo, DOWN, buff=0.13)
        self.play(Create(o3), FadeIn(depo), LaggedStart(*[FadeIn(i, scale=.7) for i in icerik], lag_ratio=.05), FadeIn(dt), run_time=1.2); self.wait(1.6)

        # ── Alt şerit: soru ──
        cizgi = Line([-6.7, -0.25, 0], [2.9, -0.25, 0], stroke_color=CIZGI, stroke_width=2)
        e2 = yazi("HER SORUDA", boyut=20, renk_=KIRMIZI, kalin=True).move_to([-5.85, -0.55, 0])
        sk = kart(2.75, 1.2, kenar=KIRMIZI, kalinlik=3).move_to([-5.45, ALT, 0])
        st = VGroup(yazi("“Sınava geç kalırsam", boyut=18), yazi("alınır mıyım?”", boyut=18)).arrange(DOWN, buff=.08).move_to(sk)
        self.play(Create(cizgi), FadeIn(e2), FadeIn(sk), FadeIn(st), run_time=0.9); self.wait(1.2)
        sv = VGroup(kart(1.75, 0.42, dolgu=KIRMIZI_ACIK, kenar=KIRMIZI, yaricap=0.07), kod("0,09 0,49 …", boyut=15, renk_=KIRMIZI_KOYU)); sv[1].move_to(sv[0]); sv.move_to([-2.3, ALT, 0])
        o4 = ok(-4.05, -3.25, KIRMIZI).set_y(ALT); svt = yazi("aynı modelle göm", boyut=18, renk_=METIN).next_to(sv, DOWN, buff=0.15)
        self.play(Create(o4), FadeIn(sv, shift=RIGHT * .2), FadeIn(svt), run_time=0.9); self.wait(1.3)

        # en yakın üç
        o5 = Arrow([-1.35, ALT + .15, 0], [3.0, UST - .5, 0], buff=0, stroke_width=4, color=KIRMIZI, tip_length=.2)
        arat = yazi("4 · en yakın 3 parçayı bul", boyut=20, renk_=KIRMIZI_KOYU, kalin=True).move_to([4.6, -0.42, 0])
        self.play(Create(o5), FadeIn(arat), run_time=.9)
        secili = [icerik[1], icerik[3], icerik[8]]
        self.play(*[i[0].animate.set_fill(KIRMIZI_ACIK).set_stroke(KIRMIZI, 3) for i in secili], run_time=.6); self.wait(1.4)

        istem = kart(2.75, 2.35, kenar=KIRMIZI, kalinlik=3).move_to([1.25, -2.15, 0])
        gelen = VGroup(*[dilim(KIRMIZI, KIRMIZI_ACIK, g=2.2, y=.34) for _ in range(3)]).arrange(DOWN, buff=.1)
        ss = VGroup(kart(2.2, .4, dolgu=KART, kenar=CIZGI, yaricap=.07), yazi("+ soru", boyut=17)); ss[1].move_to(ss[0])
        gelen.set_z_index(5); ss.set_z_index(5)
        ic = VGroup(gelen, ss).arrange(DOWN, buff=.14).move_to(istem).shift(DOWN * .1)
        it = yazi("5 · isteme koy", boyut=18, renk_=METIN).next_to(istem, UP, buff=.08)
        self.play(FadeOut(o5), FadeIn(istem), FadeIn(it), *[FadeIn(g, shift=DOWN * .5 + LEFT * .5) for g in gelen], FadeIn(ss), run_time=1.3); self.wait(1.5)

        ck = kart(3.1, 2.35, dolgu=KART, kenar=KARSIT, kalinlik=3).move_to([5.15, -2.15, 0])
        ct = VGroup(yazi("İlk on dakika içinde", boyut=19), yazi("alınırsınız. [2]", boyut=19),
                    yazi("Kaynak: Lisans Yön.,", boyut=16, renk_=KARSIT, kalin=True), yazi("Madde 30", boyut=16, renk_=KARSIT, kalin=True)).arrange(DOWN, buff=.13).move_to(ck)
        o6 = ok(2.72, 3.5, KIRMIZI).set_y(-2.15); cet = yazi("6 · cevapla, kaynağı göster", boyut=18, renk_=METIN).next_to(ck, UP, buff=.08)
        self.play(Create(o6), FadeIn(ck), FadeIn(cet), LaggedStart(*[FadeIn(t) for t in ct], lag_ratio=.25), run_time=1.5); self.wait(4.5)

        # ── Son kare ──
        self.play(*[FadeOut(m) for m in self.mobjects[1:]], run_time=.7)
        son = VGroup(yazi("Model belgeyi bilmiyor.", boyut=34, kalin=True), yazi("Ona doğru parçayı siz götürüyorsunuz.", boyut=30, renk_=KIRMIZI, kalin=True),
                     yazi("parçala → göm → sakla → ara → isteme koy → cevapla", boyut=22, renk_=METIN_IKINCIL)).arrange(DOWN, buff=.35)
        self.play(FadeIn(son, shift=UP * .2), run_time=.8); self.wait(3.5)
