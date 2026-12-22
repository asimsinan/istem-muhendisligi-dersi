# -*- coding: utf-8 -*-
"""V8.2 (Anlam Haritası) ve V8.3 (Mini RAG) sayfalarının verisi: cümle ve parçaların bge-m3 vektörleri.

Hocanın makinesinde (Ollama açık, bge-m3 inmiş) bir kez çalışır; ek paket istemez.
  cd hafta-08 && python3 ../sunumlar/_uretici/h08_site_vektor.py     → site-vektor.json
"""
import json, re, urllib.request
from pathlib import Path

KOK = Path(__file__).resolve().parent.parent.parent / "hafta-08"

CUMLE = {
 "tr": ["Kayıt dondurma başvurusu dönemin ilk iki haftasında yapılır.", "Üniversiteden ayrılmak isteyen öğrenci ilişik kesme formunu doldurur.", "Yatay geçiş başvuruları güz yarıyılında alınır.",
        "Sınava geç kalan öğrenci ilk on dakika içinde içeri alınır.", "Kopya çeken öğrenci o sınavdan sıfır alır.", "Notuna itiraz eden öğrenci üç iş günü içinde dilekçe verir.", "Bütünleme sınavında alınan not önceki notun yerine geçer.",
        "Öğrenim ücretini yatırmayan öğrenci ders seçemez.", "Açılmayan dersin ücreti öğrenciye iade edilir.", "Başarı bursu her ayın ilk haftası hesaba yatırılır.",
        "Teorik derslerin yüzde yetmişine devam zorunludur.", "Raporlu öğrenci belgesini beş iş günü içinde teslim eder.", "Yaz okulunda en fazla yirmi kredilik ders alınabilir.",
        "Yemekhane öğle saatinde on bir buçukta açılır.", "Kantinde dondurma ve soğuk içecek satılır.", "Yurtta gece on birden sonra giriş yapılmaz.", "Spor salonu hafta sonu kapalıdır.",
        "Kütüphaneden alınan kitap on beş günde geri verilir.", "Kampüse gelen son otobüs gece on birde kalkar.", "Kaybolan öğrenci kartı için yeni kart çıkarılır.",
        "Bitirme projesi iki kişilik gruplarla yapılır.", "Staj defteri bölüm sekreterliğine bırakılır.", "Laboratuvarda anahtar masada bırakılmaz.", "Ders notları öğrenme yönetim sisteminden indirilir."],
 "en": ["Requests for a leave of absence are due in the first two weeks of the semester.", "Students who withdraw from the university must complete an exit form.", "Transfer applications are accepted for the fall semester only.",
        "Late students are admitted to an exam during the first ten minutes.", "A student caught cheating receives a zero on that exam.", "Grade appeals must be filed in writing within three business days.", "A makeup exam grade replaces the earlier grade.",
        "Students with an unpaid balance cannot register for courses.", "Tuition for a canceled course is refunded.", "Merit scholarships are deposited in the first week of each month.",
        "Attendance is required for at least 70 percent of lectures.", "Medical documentation must be submitted within five business days.", "Students may take up to eight credits in the summer session.",
        "The dining hall opens for lunch at 11:30.", "The snack bar sells ice cream and cold drinks.", "Residence hall doors are locked after 11 p.m.", "The gym is closed on weekends.",
        "Library books are due back in fifteen days.", "The last campus shuttle leaves at 11 p.m.", "A replacement is issued for a lost student ID card.",
        "Capstone projects are completed in teams of two.", "Internship reports are dropped off at the department office.", "Do not leave the key on the lab bench.", "Lecture notes can be downloaded from the course site."]}
SORU = {
 "tr": ["Okula bir dönem ara verebilir miyim?", "Kaydımı dondurmak istiyorum.", "Param geri verilir mi?", "Hastalandım, ne yapmalıyım?", "Dersi kaç kez kaçırabilirim?", "Aldığım puan düşük geldi.", "Acıktım, nereye gidebilirim?", "Akşam geç kalırsam eve nasıl dönerim?", "Kimliğimi kaybettim.", "Okulu bırakıyorum."],
 "en": ["Can I take a semester off?", "I want to freeze my enrollment.", "Will I get my money back?", "I got sick. What should I do?", "How many classes can I miss?", "My score came back lower than I expected.", "I'm hungry. Where can I go?", "How do I get home if I stay late?", "I lost my ID.", "I'm dropping out of school."]}

MADDE = {"lisans-yonetmeligi-2026.txt": [26, 30, 36, 40], "yaz-donemi-yonetmeligi.txt": [8, 11, 16], "lisansustu-yonetmeligi.txt": [17, 28, 29]}
EN_BELGE = {
"undergraduate-handbook.txt": """Course load

SECTION 1. (1) The standard course load is 15 credits per semester.

(2) From the third semester on, the maximum load depends on the cumulative GPA:

(a) Students with a GPA below 2.00 may take up to 15 credits.

(b) Students with a GPA between 2.00 and 2.99 may take up to 18 credits.

(c) Students with a GPA of 3.00 or higher may take up to 21 credits.

(3) First-year students may not take courses from the upper division.

Exam rules

SECTION 2. (1) Exam dates are announced at least two weeks in advance.

(2) No student may be scheduled for more than three exams on the same day.

(3) Students may not leave the room during the first fifteen minutes, even if they have finished. Students who arrive late are admitted during the first ten minutes of the exam. Students who arrive after the first ten minutes are not admitted.

(4) A student who cheats, or who helps another student cheat, receives a zero on the exam and is referred to the Office of Student Conduct.

Grade appeals

SECTION 3. (1) A student may appeal a course grade in writing to the department chair within three business days after the grade is posted.

(2) The instructor responds with a written explanation within three business days. A grade is changed only with the approval of the college committee.

Attendance

SECTION 4. (1) Students must attend at least 70 percent of lectures and 80 percent of labs.

(2) Students representing the university at an approved event are not marked absent.
""",
"summer-session-policy.txt": """Summer course load

SECTION 1. (1) Summer enrollment is optional.

(2) A student may take up to eight credits in the summer session.

(3) A student with no failing grades and a GPA of 2.50 or higher may take courses from the following year in the summer.

(4) If a chosen course is canceled or conflicts with another course, the student may switch to an open course without exceeding eight credits.

Summer attendance

SECTION 2. (1) Attendance rules apply in the summer as well: at least 70 percent of lectures and 80 percent of labs.

(2) Having met the attendance requirement during the regular semester does not waive attendance in the summer session.

Refunds

SECTION 3. (1) Tuition for a course that is canceled or dropped because of a schedule conflict is refunded if the student does not switch to another course.
""",
"graduate-handbook.txt": """Grading

SECTION 1. (1) Graduate courses are graded as follows: 90-100 A, 85-89 A-, 80-84 B+, 75-79 B, 70-74 B-, 60-69 C, 0-59 F.

(2) Seminar courses are graded pass or fail and are not included in the GPA.

Thesis stage

SECTION 2. (1) To begin the thesis, a master's student must pass all courses with a GPA of at least 3.00 and complete at least 24 credits, including the seminar.

Time to degree

SECTION 3. (1) The master's program with thesis normally takes four semesters and must be completed in no more than six semesters.

(2) The program may be completed in three semesters at the earliest, at least two of which must be spent on the thesis.

(3) A student who does not finish within the maximum time is dismissed from the program.
"""}
RAG_SORU = {
 "tr": ["Sınava geç kalırsam içeri alınır mıyım?", "Ortalamam 3,20. Bir dönemde en fazla kaç AKTS'lik ders alabilirim?", "Aldığım nota itiraz etmek için ne kadar sürem var?", "Yaz okulunda en fazla kaç kredilik ders alabilirim?",
        "Yaz okulunda seçtiğim ders açılmazsa yatırdığım para ne olur?", "Tezli yüksek lisans en geç kaç dönemde bitirilmek zorunda?", "Yüksek lisans dersinden 72 alan öğrencinin harf notu ne olur?", "Zorunlu staj kaç iş günü sürer?"],
 "en": ["Will I be let in if I'm late for an exam?", "My GPA is 3.2. How many credits can I take in one semester?", "How long do I have to appeal a grade?", "How many credits can I take in the summer?",
        "What happens to my money if my summer class is canceled?", "What is the longest a master's with thesis can take?", "What letter grade is a 72 in a graduate course?", "How many days is the required internship?"]}


def gom(m):
    v = []
    for i in range(0, len(m), 16):
        r = urllib.request.Request("http://localhost:11434/api/embed", data=json.dumps({"model": "bge-m3", "input": m[i:i + 16], "truncate": False}).encode("utf-8"), headers={"Content-Type": "application/json"})
        v += json.loads(urllib.request.urlopen(r, timeout=600).read().decode("utf-8"))["embeddings"]
    return [[round(x, 4) for x in a] for a in v]


BAS = re.compile(r"(?m)^(?:[^\n]{1,110}\n\n)?(?:GEÇİCİ )?(?:MADDE|SECTION)\s*(\d+)")


def tr_belgeler():
    cikti = {}
    for ad, nolar in MADDE.items():
        m = (KOK / "belgeler" / ad).read_text(encoding="utf-8")
        b = [(x.start(), int(x[1])) for x in BAS.finditer(m)] + [(len(m), None)]
        cikti[ad] = "".join(m[a:c] for (a, n), (c, _) in zip(b, b[1:]) if n in nolar and not m[a:a + 60].startswith("GEÇİCİ"))
        cikti[ad] = re.sub(r"\n\n[^\n]*BÖLÜM\n\n[^\n]*\n*", "\n\n", cikti[ad])
    return cikti


def parcala(belgeler, yol):
    p = []
    for ad, m in belgeler.items():
        b = [(x.start(), x[1]) for x in BAS.finditer(m)]
        def madde(i, j):
            o = [n for y, n in b if y <= i][-1:] + [n for y, n in b if i < y < j]
            return o[0] if len(o) == 1 else f"{o[0]}–{o[-1]}"
        if yol == "madde":
            s = [y for y, _ in b] + [len(m)]; aralik = list(zip(s, s[1:]))
        else:
            adim = 400 if yol == "sabit" else 340; aralik = []; i = 0
            while True:
                aralik.append((i, min(i + 400, len(m))))
                if i + 400 >= len(m): break
                i += adim
        p += [{"belge": ad, "madde": madde(i, j), "bas": i, "son": j} for i, j in aralik]
    return p


if __name__ == "__main__":
    cikti = {"model": "bge-m3"}
    for dil in ("tr", "en"):
        belgeler = tr_belgeler() if dil == "tr" else EN_BELGE
        parcalar = {y: parcala(belgeler, y) for y in ("sabit", "ortusme", "madde")}
        cikti[dil] = {"cumle": CUMLE[dil], "cumle_v": gom(CUMLE[dil]), "soru": SORU[dil], "soru_v": gom(SORU[dil]), "belgeler": belgeler, "parcalar": parcalar,
                      "parca_v": {y: gom([belgeler[p["belge"]][p["bas"]:p["son"]] for p in ps]) for y, ps in parcalar.items()}, "rag_soru": RAG_SORU[dil], "rag_soru_v": gom(RAG_SORU[dil])}
        print(dil, {y: len(p) for y, p in parcalar.items()}, {a: len(m) for a, m in belgeler.items()})
    (KOK / "site-vektor.json").write_text(json.dumps(cikti, ensure_ascii=False), encoding="utf-8")
    print("✔ hafta-08/site-vektor.json yazıldı")
