# -*- coding: utf-8 -*-
"""PDF -> düz metin. pdftotext -layout çıktısını paragraflara toplar; madde başlığını maddesinin üstüne koyar."""
import sys, re, io, subprocess
MADDE = re.compile(r"^(GEÇİCİ MADDE|EK MADDE|MADDE)\s*\d+")
BOLUM = re.compile(r"^(BİRİNCİ|İKİNCİ|ÜÇÜNCÜ|DÖRDÜNCÜ|BEŞİNCİ|ALTINCI|YEDİNCİ|SEKİZİNCİ|DOKUZUNCU|ONUNCU|ON BİRİNCİ|ON İKİNCİ) BÖLÜM$")
YENI = re.compile(r"^\(\d+\)|^[a-zçğıöşü]{1,2}\)\s|^\d+\)\s")
def temizle(pdf):
    ham = subprocess.run(["pdftotext", "-layout", pdf, "-"], capture_output=True, text=True).stdout.replace("\x0c", "\n")
    sat = [re.sub(r"\s+", " ", l).strip() for l in ham.split("\n")]
    sat = [l for l in sat if not re.fullmatch(r"\d{1,3}", l)]          # sayfa numarası
    par, buf = [], []
    def bos():
        if buf:
            t = buf[0]
            for l in buf[1:]:
                t = t + l if t.endswith("-") else t + " " + l            # "eğitim-" + "öğretim": tire korunur
            par.append(t); buf.clear()
    for i, l in enumerate(sat):
        if not l:
            if buf and re.search(r"[.:;]$", buf[-1]): bos()      # sayfa sonu paragrafı bölmesin
            continue
        sonraki = next((x for x in sat[i+1:] if x), "")
        baslik = (len(l) < 110 and not re.search(r"[.,;:]$", l) and MADDE.match(sonraki) and not MADDE.match(l) and not YENI.match(l))
        if MADDE.match(l) or BOLUM.match(l) or YENI.match(l) or baslik: bos()
        buf.append(l)
        if baslik or BOLUM.match(l): bos()
    bos()
    return par
if __name__ == "__main__":
    p = temizle(sys.argv[1]); io.open(sys.argv[2], "w", encoding="utf-8").write("\n\n".join(p) + "\n")
    t = "\n\n".join(p); print(sys.argv[2], len(t), "karakter,", len(p), "paragraf, MADDE:", len(re.findall(r"(?m)^(?:GEÇİCİ |EK )?MADDE\s*\d+", t)))
