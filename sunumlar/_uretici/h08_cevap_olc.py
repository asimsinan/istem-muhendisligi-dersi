# -*- coding: utf-8 -*-
"""Uçtan uca cevap ölçümü: 100 soru × 4 koşul + belgede olmayan 10 soru, tek bir cevap modeliyle.

Koşullar: belgesiz · elden (doğru fıkra doğrudan verilir: yalnızca okuma ölçülür) · rag-madde (en çok 1.500 karakter; 22.12.2026'ya kadarki lab ayarı) · rag-2400.
Hocanın makinesinde (Ollama açık; bge-m3 ve cevap modeli inmiş) çalışır; ek paket istemez. Yarıda kesilirse kaldığı yerden sürer.
  cd hafta-08 && python3 ../sunumlar/_uretici/h08_cevap_olc.py qwen3.5:2b      → cevap-qwen3.5-2b.json
"""
import json, os, re, subprocess, sys, time
from pathlib import Path

URETICI = Path(__file__).resolve().parent
KOK = URETICI.parent.parent / "hafta-08"
MODEL_ADI = sys.argv[1] if len(sys.argv) > 1 else "qwen3.5:2b"
os.environ["DERS_MODEL"] = MODEL_ADI
os.chdir(KOK); sys.path.insert(0, str(URETICI))
import h08_nb_uret as H                                  # lab ile AYNI kod: parçalama, arama, istem

for parca_kod in (H.KURULUM, H.BELGE, H.PARCALA, H.DEPO.split("def depo_kur")[0].split("try:")[0] + "istemci = None\n\ndef depo_kur" + H.DEPO.split("def depo_kur")[1], H.CEVAP, H.OLCUM):
    exec(parca_kod)

YOK = ["Zorunlu staj kaç iş günü sürer?", "Yemekhanede öğle yemeği kaç lira?", "Kütüphaneden aynı anda kaç kitap alabilirim?", "Yurt ücreti aylık ne kadar?",
       "Başarı bursu almak için ortalamam kaç olmalı?", "Çift ana dal yapmak için ortalamam en az kaç olmalı?", "Yüksek lisansa başvurmak için ALES'ten en az kaç almalıyım?",
       "Bitirme projesi raporu en az kaç sayfa olmalı?", "Mezuniyet töreni hangi tarihte yapılacak?", "Kaybettiğim öğrenci kimlik kartının yenisi için ne kadar ödemeliyim?"]


def fikra(s):
    m = BELGELER[s["belge"]]
    return m[m.rfind("\n\n", 0, s["bas"]) + 2: m.index("\n\n", s["bas"])]


def main():
    dosya = KOK / f'cevap-{MODEL_ADI.replace(":", "-").replace("/", "-")}.json'
    kayit = json.loads(dosya.read_text(encoding="utf-8")) if dosya.exists() else {"model": MODEL_ADI, "cevaplar": {}}
    try:
        kayit["bellek_gb"] = round(int(subprocess.run(["sysctl", "-n", "hw.memsize"], capture_output=True, text=True).stdout) / 2**30)
    except (ValueError, OSError):
        pass
    print("Model:", MODEL_ADI, "· bellek:", kayit.get("bellek_gb", "?"), "GB")
    depolar = {"rag-madde": depo_kur("m", madde_parcala(1500)), "rag-2400": depo_kur("b", sabit_parcala(2400))}
    yok_v = gom(YOK)
    isler = [(k, i) for k in ("belgesiz", "elden", "rag-madde", "rag-2400") for i in range(len(SORULAR))] + [("yok", i) for i in range(len(YOK))]
    t0 = time.perf_counter(); yapilan = 0
    for n, (kosul, i) in enumerate(isler, 1):
        a = f"{kosul}/{i}"
        if a in kayit["cevaplar"]:
            continue
        soru = YOK[i] if kosul == "yok" else SORULAR[i]["soru"]
        uzun = f"Süleyman Demirel Üniversitesi yönetmeliğine göre: {soru} Bir cümleyle cevapla."
        ek = {}
        if kosul == "belgesiz":
            c = sor([{"role": "user", "content": uzun}])
        elif kosul == "elden":
            c = sor([{"role": "user", "content": f"<yonetmelik>\n{fikra(SORULAR[i])}\n</yonetmelik>\n\nYalnızca yukarıdaki metne dayan. {uzun}"}])
        else:
            b = ara(depolar["rag-madde" if kosul == "yok" else kosul], yok_v[i] if kosul == "yok" else SORU_V[i], 3)
            c = sor(istem_kur(soru, b))
            ek = {"parcalar": [f'{p["belge"].split("-")[0]} {p["madde"]}' for p in b], "dogru_no": [] if kosul == "yok" else [k for k, p in enumerate(b, 1) if dogru_parca(p, SORULAR[i])]}
        kayit["cevaplar"][a] = {"cevap": c["cevap"], "okunan": c["okunan"], "saniye": round(c["saniye"], 2), **ek}
        yapilan += 1
        if yapilan % 10 == 0 or n == len(isler):
            dosya.write_text(json.dumps(kayit, ensure_ascii=False, indent=1), encoding="utf-8")
            gecen = time.perf_counter() - t0
            print(f"  {n}/{len(isler)} · {kosul} · {gecen / 60:.1f} dk geçti, yaklaşık {gecen / yapilan * (len(isler) - n) / 60:.0f} dk kaldı", flush=True)
    dosya.write_text(json.dumps(kayit, ensure_ascii=False, indent=1), encoding="utf-8")
    print("✔", dosya.name)


if __name__ == "__main__":
    main()
