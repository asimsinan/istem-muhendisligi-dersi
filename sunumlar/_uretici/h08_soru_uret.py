# -*- coding: utf-8 -*-
"""hafta-08/sorular.json üreticisi: altın soru seti.

Her sorunun 'alinti'sı belgede birebir ve TEK kez geçmek zorundadır; madde numarası metinden doğrulanır.
Kullanım (proje kökünden):  python3 sunumlar/_uretici/h08_soru_uret.py
"""
import io, json, re
from pathlib import Path

KOK = Path(__file__).resolve().parent.parent.parent / "hafta-08"
L, Y, U = "lisans-yonetmeligi-2026.txt", "yaz-donemi-yonetmeligi.txt", "lisansustu-yonetmeligi.txt"
G, B, S, K, D, T = ("gündelik dille soru", "iki belgede benzer kural", "sayıdan kurala gitme", "kısa, kesin terim",
                    "durum anlatan soru", "tablodan cevap")

# (soru, belge, madde, cevap, alıntı, tür) — ilk 12 soru ilk denemedeki çekirdek settir.
CEKIRDEK = [
 ("Güz döneminde bir dersin en az yüzde kaçına gelmem gerekiyor?", L, "Madde 38", "Teorik derslerin en az %70'ine, varsa uygulama ve laboratuvarın en az %80'ine.", "teorik derslerin en az %70' ine, varsa dersin uygulama ve laboratuvarının en az %80' ine devam etmek zorundadır", B),
 ("Sınava geç kalırsam içeri alınır mıyım?", L, "Madde 30", "Sınavın ilk on dakikası içinde gelirseniz alınırsınız; sonra alınmazsınız. (Kural, dönem sonu ve bütünleme sınavlarını düzenleyen fıkrada yer alıyor.)", "Sınava geç kalan öğrenciler, sınavın ilk on dakikası içerisinde sınava katılabilirler", G),
 ("Aldığım nota itiraz etmek için ne kadar sürem var?", L, "Madde 40", "Sonucun ilanından itibaren üç iş günü; bölüm veya program başkanlığına yazılı olarak.", "ilan edildiği tarihten itibaren üç iş günü içinde bölüm veya program başkanlığına yazılı olarak iletir", G),
 ("Ortalamam 3,20. Bir dönemde en fazla kaç AKTS'lik ders alabilirim?", L, "Madde 26", "En fazla 50 AKTS (GNO 3,00 ve üzeri). Bu sınırlar üçüncü yarıyıldan itibaren geçerlidir.", "GNO’su 3,00 ve üzerinde olan öğrenciler için ders yükü en fazla 50 AKTS kredisidir", S),
 ("Okulu toplamda en fazla ne kadar süre dondurabilirim?", L, "Madde 43", "Öğrenim süresince en çok iki yıl veya dört yarıyıl. Süren hastalık ve hükümlülük hâlinde yönetim kurulu daha fazlasına karar verebilir.", "Öğrenciler öğrenimleri süresince en çok iki yıl veya dört yarıyıl kayıt dondurabilirler", G),
 ("DD aldığım dersten geçmiş sayılır mıyım?", L, "Madde 41", "DD koşullu geçer nottur: genel not ortalamanız en az 2.00 ise geçmiş sayılırsınız.", "DC ve DD notları, koşullu geçer notlardır", K),
 ("Mezuniyetime tek bir dersim kaldı ve o dersten kaldım. Ne yapabilirim?", L, "Madde 36", "GNO'nuz en az 2.00 ise ve staj hariç yalnızca o dersten FF veya FD ile kaldıysanız, bir defaya mahsus tek ders sınavına girebilirsiniz.", "başarısız olduğu ders için tek ders sınav hakkı verilir", D),
 ("Yaz okulunda en fazla kaç kredilik ders alabilirim?", Y, "Madde 8", "Toplam 20 krediyi aşmayacak şekilde (yabancı dil hazırlık sınıfı hariç).", "bir öğrenci toplam 20 krediyi aşmayacak şekilde ders alabilir", B),
 ("Yaz okulunda üst sınıftan ders almak için ortalamam en az kaç olmalı?", Y, "Madde 8", "Başarısız dersiniz olmamalı ve genel not ortalamanız 2.50 veya üzeri olmalı.", "genel not ortalamasının 2.50 ve üzerinde olması halinde yaz döneminde üst yarıyıldan ders alabilir", B),
 ("Yaz okulunda seçtiğim ders açılmazsa yatırdığım para ne olur?", Y, "Madde 16", "Ders değişikliği yapmazsanız ücret iade edilir.", "ders değişikliği yapılmaması durumunda öğrencilere iade edilir", G),
 ("Tezli yüksek lisans en geç kaç dönemde bitirilmek zorunda?", U, "Madde 29", "En çok altı yarıyılda.", "program en çok altı yarıyılda tamamlanır", G),
 ("Yüksek lisans dersinden 72 alan öğrencinin harf notu ne olur?", U, "Madde 17", "CC (70-74 arası).", "70-74 CC 2,0", T),
]

EK = [
 # ── Lisans ────────────────────────────────────────────────────────────────
 ("Üniversiteye kaydımı postayla yaptırabilir miyim?", L, "Madde 6", "Hayır; posta ile yapılan başvurular kabul edilmez.", "Posta ile yapılan başvurular kabul edilmez", G),
 ("Bir belgem eksik, yine de kayıt olabilir miyim?", L, "Madde 6", "Hayır; eksik belge ile kayıt yapılamaz.", "Eksik belge ile kayıt yapılamaz", G),
 ("Kayıt yenilemediğim dönem öğrenim süremden sayılır mı?", L, "Madde 7", "Evet, öğrenim süresine dâhil edilir.", "Kayıt yenilenmeyen dönem öğrenim süresine dâhil edilir", G),
 ("Harcı yatırdım ama ders seçmedim. Öğrenci belgesi alabilir miyim?", L, "Madde 7", "Hayır; kaydını yenilemeyen öğrenciye o dönem öğrenci belgesi verilmez.", "kaydını yenilemeyen öğrencilere o dönem içinde öğrenci belgesi verilmez", D),
 ("Kayıt yenileme tarihini kaçırdım, ne yapmalıyım?", L, "Madde 7", "Mazeretinizi anlatan dilekçe ve belgelerle biriminize başvurun; yönetim kurulu kabul ederse ders kaydı yapabilirsiniz.", "Zamanında kayıt yenileyemeyen öğrenciler, mazeret gerekçelerini ifade eden dilekçe", D),
 ("Seçmeli dersimi değiştirmek istiyorum, nasıl yaparım?", L, "Madde 8", "Ekleme-bırakma bitiminden sonraki üç iş günü içinde bölüme dilekçe verirsiniz; yönetim kurulu onayıyla öğrenci işleri yapar.", "Seçmeli derslerin bırakılması veya değiştirilmesi işlemleri", G),
 ("Ekle-bırak haftası bitti. Sistemden ders ekleyebilir miyim?", L, "Madde 8", "Hayır.", "Ders ekleme-bırakma tarihlerinden sonra OBS üzerinden ders ekleme-bırakma işlemi yapılamaz", G),
 ("Cumartesi günü sınav yapılabilir mi?", L, "Madde 13", "Evet; gerekli görülürse ilgili yönetim kurulu kararıyla hafta sonu ders veya sınav yapılabilir.", "hafta sonları ders veya sınav yapılabilir", G),
 ("Dört yıllık bölümü en fazla kaç yılda bitirmem gerekiyor?", L, "Madde 14", "Azami yedi yıl.", "Dört yıllık lisans programları için yedi yıl", G),
 ("Hazırlıkta geçen yıl azami öğrenim süresine sayılıyor mu?", L, "Madde 14", "Hayır, dâhil değildir.", "Hazırlık programlarında geçirilen süreler program süresine", G),
 ("Erasmus'ta geçirdiğim dönem azami süreme dâhil mi?", L, "Madde 14", "Evet, değişim programında geçen dönemler dâhildir.", "Değişim programları kapsamında yurt içi veya yurt dışı yükseköğretim kurumlarında geçirilen dönemler", G),
 ("Harcımı ödemezsem okuldan atılır mıyım?", L, "Madde 14", "Azami süre içinde hayır; ancak dört yıl üst üste ödememe ve kayıt yenilememe hâlinde Senato kararı ve YÖK onayıyla ilişik kesilebilir.", "dört yıl üst üste katkı payı veya öğrenim ücretinin ödenmemesi", D),
 ("Yan dal sertifikası diploma sayılır mı?", L, "Madde 17", "Hayır.", "Yan dal sertifikası diploma yerine geçmez", K),
 ("Değişim programıyla en fazla kaç dönem başka bir üniversitede okuyabilirim?", L, "Madde 19", "En fazla iki yarıyıl.", "en fazla iki yarıyıl ilgili kurumlara gönderilebilirler", G),
 ("Başka üniversiteden lisans bölümüne bahar döneminde yatay geçiş yapabilir miyim?", L, "Madde 20", "Hayır; lisans için kurumlar arası yatay geçiş yalnızca güz yarıyılında yapılır.", "lisans programları için sadece güz yarıyılında", G),
 ("Ön lisanstan geldim. Üçüncü sınıf derslerinden muaf olabilir miyim?", L, "Madde 21", "Hayır; yalnızca birinci ve ikinci sınıf dersleri için muafiyet başvurusu yapılabilir.", "sadece birinci ve ikinci sınıf müfredatında yer alan dersler için", D),
 ("Ön koşullu bir dersi, ön koşulunu geçmeden alabilir miyim?", L, "Madde 23", "Hayır.", "ön koşullu dersler alınamaz", K),
 ("Birinci sınıftan kalan dersim varken üçüncü sınıf dersi alabilir miyim?", L, "Madde 26", "Hayır; birinci sınıf derslerinin tümünü başarmadan üçüncü sınıf dersi alınamaz.", "birinci sınıf derslerinin tümünden başarılı olmadan üçüncü sınıf derslerini", D),
 ("Ortalamam 1,80. Bu dönem en çok kaç AKTS alabilirim?", L, "Madde 26", "En fazla 30 AKTS.", "1,99 ve daha az olan öğrencinin bir yarıyıldaki ders yükü", S),
 ("Birinci sınıftayım, üst sınıftan ders alabilir miyim?", L, "Madde 26", "Hayır (muafiyet ya da önceki öğrenimin tanınması yoksa).", "hazırlık ve birinci sınıf öğrencileri üstten ders alamaz", G),
 ("Bölümümün müfredatında olmayan derslerden bir dönemde kaç tane alabilirim?", L, "Madde 27", "En fazla iki program dışı ders.", "Bir dönemde en fazla iki adet PD alınabilir", G),
 ("Geçtiğim dersi notumu yükseltmek için tekrar alabilir miyim?", L, "Madde 28", "Evet.", "daha önce aldıkları ve başardıkları dersleri yeniden alabilir", G),
 ("Kaldığım seçmeli dersin yerine başka bir seçmeli alabilir miyim?", L, "Madde 28", "Evet; aynı dönemdeki (varsa aynı gruptaki) farklı bir seçmeli dersi alabilirsiniz.", "farklı bir seçmeli dersi de alabilir", D),
 ("Bir dersi tekrar aldım. Ortalamama hangi notum sayılır?", L, "Madde 28", "En son alınan not.", "alınan en son not dikkate alınır", B),
 ("Vizenin ders notuna etkisi en fazla yüzde kaç olabilir?", L, "Madde 29", "Vize dönem içi çalışmalarından biridir; dönem içi çalışmaların toplam katkısı en az %20, en çok %50 olabilir.", "en az %20, en çok %50", G),
 ("Sınav tarihleri ne kadar önceden duyurulur?", L, "Madde 30", "En az iki hafta önce.", "sınavlardan en az iki hafta öncesinde", G),
 ("Aynı gün en fazla kaç sınavım olabilir?", L, "Madde 30", "Bir sınıf için bir takvim gününde en fazla üç dersin yazılı sınavı (ortak zorunlu dersler hariç).", "bir takvim gününde en fazla üç dersin yazılı sınavı yapılabilir", G),
 ("Sınavı erken bitirdim, hemen çıkabilir miyim?", L, "Madde 30", "İlk on beş dakika sınav salonundan çıkılamaz.", "ilk on beş dakika sınav salonunu terk edemezler", D),
 ("Kopya çekerken yakalanan öğrenciye ne olur?", L, "Madde 30", "O sınavdan sıfır almış sayılır ve hakkında disiplin işlemi uygulanır.", "o sınavlardan sıfır almış sayılır", G),
 ("Hastalandım ve vizeye giremedim. Raporum mazeret sayılır mı?", L, "Madde 33", "Tam teşekküllü bir sağlık kurumundan alınan rapor mazeret hâlleri arasındadır; mazeret hakkını ilgili yönetim kurulu verir.", "sağlık raporu ile belgelenen sağlık sorunu", D),
 ("Mazeretim bittikten sonra kaç gün içinde başvurmalıyım?", L, "Madde 33", "İlk beş iş günü içinde, belgelerle birlikte.", "Öğrenci, mazeretinin sona ermesini", G),
 ("Raporluyken sınava girersem sınavım sayılır mı?", L, "Madde 33", "Hayır, geçersiz sayılır.", "sınavları geçersiz sayılır", D),
 ("Finalde geçtim ama notumu yükseltmek için bütünlemeye girebilir miyim?", L, "Madde 35", "Evet; OBS üzerinden bütünlemeye kayıt yaptırmanız gerekir.", "bütünleme sınavına katılabilirler", D),
 ("Bütünlemede finalden düşük alırsam hangisi geçerli olur?", L, "Madde 35", "Bütünleme notu geçerlidir ve öncekinin yerine geçer.", "Bütünleme sınavında alınan başarı notu geçerlidir", D),
 ("Tek ders sınavı ne zaman yapılır?", L, "Madde 36", "Bütünleme sınavlarının bitişinden itibaren on beş gün içinde.", "bütünleme sınavlarının bitiş tarihinden itibaren on beş gün içinde", K),
 ("Azami sürem doldu. Kaç ek sınav hakkım var?", L, "Madde 37", "Başarısız olunan bütün dersler için iki ek sınav hakkı.", "iki ek sınav hakkı verilir", D),
 ("Ek sınavlardan sonra kaç dersim kalırsa ek süre alabilirim?", L, "Madde 37", "Başarısız ders sayısını beşe kadar düşürenlere dört dönem ek süre verilir.", "toplamda beş derse kadar düşürenlere dört dönem ek süre verilir", S),
 ("Devamını aldığım ama kaldığım dersi tekrar alırken derse gelmek zorunda mıyım?", L, "Madde 38", "Hayır, devamdan muafsınız (bazı fakülteler hariç).", "dersin devamından muaftır", D),
 ("Üniversite adına turnuvaya gidiyorum. O günler yok yazılır mıyım?", L, "Madde 38", "Üniversitenin ilgili birimince görevlendirildiyseniz hayır; görevli olunan tarihlerde devam zorunluluğu aranmaz.", "görevli oldukları tarihlerdeki derslerinde devam zorunluluğu aranmaz", D),
 ("Finalden en az kaç almam lazım?", L, "Madde 39", "50; altında alan başarısız sayılır.", "50 puanın altında not alan öğrenciler başarısız kabul edilir", G),
 ("Staj notum ortalamama katılır mı?", L, "Madde 42", "Hayır; G ve K notları GNO hesabında dikkate alınmaz.", "G ve K notu aldığı dersler GNO hesaplamasında dikkate alınmaz", G),
 ("Kayıt dondurma başvurusunu dönemin kaçıncı haftasına kadar yapmalıyım?", L, "Madde 43", "Dönemin ilk iki haftası içinde (olağanüstü durumlar hariç).", "dönemin ilk iki haftası içinde yapılır", G),
 ("Kaydımı dondurduğum dönemde sınavlara girebilir miyim?", L, "Madde 43", "Hayır.", "izinli olduğu dönemdeki sınavlara giremez", G),
 ("Kendi isteğimle okulu bırakmak için ne yapmam gerekiyor?", L, "Madde 44", "Sistemdeki ilişik kesme formunu doldurmanız gerekir.", "ilişik kesme formunu doldurması", G),
 ("Okuldan ayrılırsam o dönem ödediğim harç geri verilir mi?", L, "Madde 44", "Hayır, iade edilmez.", "ilgili dönemde yatırdıkları katkı payları", G),
 ("Mezun olmak için ortalamam en az kaç olmalı?", L, "Madde 45", "En az 2,00 GNO.", "en az 2,00 GNO sağlayan", G),
 ("Lisansı yarıda bırakırsam ön lisans diploması alabilir miyim?", L, "Madde 46", "İlk dört dönemin tüm derslerini başarıp o dönemlerin GNO'su en az 2.00 ise, talep hâlinde ilişik kesilerek verilir.", "Üniversite ile ilişiği kesilerek ön lisans diploması verilir", D),
 ("Onur belgesi almak için ortalamam kaç olmalı?", L, "Madde 48", "Normal sürede mezun olanlardan GNO 3,00-3,49 başarı belgesi, 3,50-4,00 üstün başarı belgesi.", "GNO 3,00-3,49 olan öğrencilere başarı belgesi", G),
 ("2024'te kaydoldum. Başarı durumum hangi kurallara göre belirlenir?", L, "Geçici Madde 1", "Kayıt olduğunuz tarihteki mevzuata göre.", "kayıt oldukları tarihteki mevzuat hükümlerine göre belirlenir", D),
 ("Dört yıllık bölümden mezun olmak için toplam kaç AKTS gerekiyor?", L, "Madde 16", "Dört yıllık programlar en az 240 AKTS olarak planlanır; mezuniyet için kendi programınızın toplam kredisini tamamlamanız gerekir.", "dört yıl süreli lisans programları en az 240 AKTS kredisi", G),
 ("Uzaklaştırma cezası aldığım dönem öğrenim süremden düşülür mü?", L, "Madde 14", "Hayır; uzaklaştırma süresi öğrenim süresine dâhildir.", "süreli uzaklaştırma cezası alan öğrencilerin", D),
 ("Final sınavına girebilmek için ne gerekiyor?", L, "Madde 34", "Derse kayıtlı olmak ve devam şartını sağlamış olmak.", "o derse kayıtlı olmak ve gerekli devam şartlarını sağlamış olmak", G),
 ("Dedem vefat etti ve sınava giremedim. Bu mazeret sayılır mı?", L, "Madde 33", "Birinci ve ikinci dereceden yakının vefatı mazeret hâlleri arasındadır; mazeret hakkını ilgili yönetim kurulu verir.", "Birinci ve ikinci dereceden yakının vefatı", D),
 # ── Yaz dönemi ───────────────────────────────────────────────────────────
 ("Yaz okulunda geçen süre öğrenim süremden sayılır mı?", Y, "Madde 7", "Hayır.", "Yaz döneminde geçen süre eğitim-öğretim süresinden sayılmaz", G),
 ("Yaz okulunda açılacak dersler en geç ne zaman duyurulur?", Y, "Madde 8", "En geç Haziran ayının ikinci haftası.", "en geç Haziran ayının ikinci haftası ilan edilir", G),
 ("Yaz okuluna katılmak zorunlu mu?", Y, "Madde 8", "Hayır, öğrencinin isteğine bağlıdır.", "Yaz döneminde ders almak öğrencinin isteğine bağlıdır", G),
 ("Yaz okulunda bir dersin açılması için kaç öğrenci gerekir, kim karar verir?", Y, "Madde 8", "Sayıyı Kurulun önerisi üzerine Üniversite Yönetim Kurulu belirler.", "gerekli öğrenci sayısı, Kurulun önerisi üzerine Üniversite Yönetim Kurulu tarafından belirlenir", G),
 ("Yaz okulunda seçtiğim iki ders çakıştı. Başka ders seçebilir miyim?", Y, "Madde 8", "Evet; alamadığınız ders sayısı kadar, toplam 20 krediyi aşmadan ders değişikliği yapabilirsiniz.", "açılmış olan derslerden ders değişikliği yapabilir", D),
 ("Yaz okulunda kayıttan sonra dersi bırakabilir miyim?", Y, "Madde 9", "Hayır; çakışan veya açılmayan dersler dışında ders bırakılamaz.", "ders bırakma işlemi yapılmaz", G),
 ("Yaz okulunda başka bir üniversiteden ders alabilir miyim?", Y, "Madde 10", "Evet; içerik, kredi ve saat ölçütleri biriminizin yönetim kurulunca önceden kabul edilmişse.", "Üniversite içinde veya dışında başka bir", G),
 ("Yaz okulunda derse devam zorunlu mu?", Y, "Madde 11", "Evet; teorik derslerin en az %70'i, uygulama ve laboratuvarın en az %80'i (yabancı dil hazırlık ve ortak zorunlu dersler hariç).", "yaz okulunda öğrencinin; bir dersin yarıyıl/yılsonu sınavına girebilmek için", B),
 ("Dönem içinde devamını almıştım. Yaz okulunda yine derse gitmem gerekir mi?", Y, "Madde 11", "Evet; dönemde devam almış olmak yaz dönemindeki devam zorunluluğunu kaldırmaz.", "bu dersin yaz döneminde devam zorunluluğunu ortadan kaldırmaz", D),
 ("Yaz okulunda tekrar aldığım dersten daha düşük not aldım. Hangisi geçerli?", Y, "Madde 12", "Son alınan not geçerlidir.", "Tekrarlanan derste önceki not ne olursa olsun alınan son not geçerlidir", B),
 ("Başka üniversitenin öğrencisiyim. SDÜ yaz okulunda aldığım notları nasıl belgelerim?", Y, "Madde 13", "Not döküm belgesi verilir.", "not döküm belgesi verilir", D),
 ("İkinci öğretim öğrencisi yaz okulunda ne kadar ücret öder?", Y, "Madde 14", "Örgün öğretim için belirlenen azami ders saati ücretinin iki katını geçemez.", "iki katını geçemez", G),
 ("Hazırlık öğrencisi yaz okulunda haftada kaç kredi ders alır?", Y, "Madde 8", "Haftalık en az 30 kredi.", "haftalık en az 30 kredi ders alabilir", G),
 # ── Lisansüstü ───────────────────────────────────────────────────────────
 ("İntihal ne demek?", U, "Madde 4", "Başkalarının fikir, yöntem, veri veya eserlerini atıf yapmadan kendi eseri gibi göstermek.", "İntihal: Başkalarının fikirlerini", K),
 ("Yüksek lisans tezi en az kaç AKTS'dir?", U, "Madde 4", "En az 60 AKTS.", "En az 60 AKTS karşılığı olan yüksek lisans tez çalışmasını", K),
 ("Başka bir üniversitenin yüksek lisans dersini alabilir miyim?", U, "Madde 9", "Bir lisansüstü programa kayıtlıysanız evet; kayıtlı olduğunuz anabilim dalı başkanlığının onayıyla özel öğrenci olarak.", "özel öğrenci olarak kabul edilebilir", G),
 ("Yüksek lisansta harcı zamanında yatırmazsam ne olur?", U, "Madde 13", "Mazeretiniz kabul edilmezse o dönem kayıt yaptıramaz ve öğrencilik haklarından yararlanamazsınız.", "o dönem için kayıt yaptıramaz ve öğrencilik haklarından yararlanamaz", D),
 ("Tezimi hangi dilde yazmalıyım?", U, "Madde 16", "Programın eğitim dilinde.", "lisansüstü programın eğitim dilinde yazılır", G),
 ("Seminer dersi ortalamaya girer mi?", U, "Madde 18", "Hayır; başarılı/başarısız değerlendirilir ve ortalamaya katılmaz.", "Seminer ve uzmanlık alan dersleri başarılı veya başarısız olarak değerlendirilir", G),
 ("Yüksek lisansta bir dersi tekrar alırsam hangi notum sayılır?", U, "Madde 18", "Son başarı notu.", "tekrar alınan derslerde son başarı notu geçerlidir", B),
 ("Tezsiz yüksek lisansta en az kaç ders almam gerekiyor?", U, "Madde 23", "En az on ders ve dönem projesi.", "en az on ders ile dönem projesi dersinden oluşur", G),
 ("Tezsiz yüksek lisans en fazla kaç dönem sürer?", U, "Madde 24", "En az iki, en çok üç yarıyıl.", "en az iki yarıyıl, en çok üç yarıyıldır", G),
 ("Tezsiz yüksek lisanstan tezliye geçebilir miyim?", U, "Madde 25", "Evet; tezli programın asgari başvuru şartlarını sağlıyorsanız.", "tezli yüksek lisans programına geçiş yapabilir", G),
 ("Tezli yüksek lisans toplam kaç AKTS?", U, "Madde 27", "En az 120 AKTS.", "120 AKTS kredisinden az olmamak koşuluyla", G),
 ("Yüksek lisansta tez aşamasına geçmek için ortalamam kaç olmalı?", U, "Madde 28", "Bütün derslerden başarılı olup en az 2,00; ayrıca seminer dâhil en az 60 AKTS.", "tez aşamasına geçebilmesi için", G),
 ("Tezli yüksek lisansı en erken kaç dönemde bitirebilirim?", U, "Madde 29", "En erken üç yarıyılda.", "en erken üç yarıyılda tamamlanabilir", G),
 ("Yüksek lisans tez savunmasından sonra tezi ne kadar sürede teslim etmeliyim?", U, "Madde 30", "Savunma tarihini izleyen bir ay içinde.", "tez savunma sınav tarihini takip eden bir ay içerisinde, üç kişiden oluşan jüri", G),
 ("Doktora tezinde hangi nitelikler aranır?", U, "Madde 31", "Bilime yenilik getirme, yeni bir yöntem geliştirme ya da bilinen bir yöntemi yeni bir alana uygulama.", "bilime yenilik getirme, yeni bir bilimsel yöntem geliştirme, bilinen bir yöntemi yeni bir alana uygulama", G),
 ("Lisanstan doğrudan doktoraya girersem en az kaç ders alırım?", U, "Madde 32", "En az 16 ders.", "en az 16 ders", S),
 ("Doktora yeterlik sınavına girmek için ortalamam kaç olmalı?", U, "Madde 33", "En az 2,50.", "Öğrencinin yeterlik sınavına girebilmesi için aldığı bütün derslerden", B),
 ("Yüksek lisans mezunu olarak girdiğim doktorayı en geç kaç dönemde bitirmeliyim?", U, "Madde 34", "Azami on iki yarıyıl.", "Doktora programı, bilimsel hazırlıkta geçen süre hariç", G),
 ("Aynı anda iki yüksek lisans programına kayıt olabilir miyim?", U, "Madde 41", "Tezsiz programlar hariç hayır.", "aynı anda birden fazla lisansüstü programa kayıt yaptırılamaz", G),
 ("Enstitünün internet sitesindeki duyuru bana tebliğ edilmiş sayılır mı?", U, "Madde 42", "Eğitim-öğretim, sınavlar ve benzeri konulardaki ilanlar için evet; kişiye özel işlemler adresinize ayrıca tebliğ edilir.", "öğrencinin şahsına yapılmış sayılır", G),
 ("Yüksek lisansta kaç puanın altı FF?", U, "Madde 17", "0-39 arası FF.", "0-39 FF 0,0", T),
 ("Tezsiz yüksek lisans uzaktan okunabilir mi?", U, "Madde 22", "Evet; ikinci öğretim ve uzaktan öğretim olarak da yürütülebilir.", "ikinci öğretim ve uzaktan öğretim olarak da yürütülebilir", G),
]

# Çekirdek 12 için otomatik ön kontrol: cevapta geçmesi beklenen sayı ya da terim (son karar okuyanındır)
ANAHTAR = [r"70", r"\bon dakika|\b10 dakika|ilk on\b|ilk 10\b", r"(üç|3) iş", r"\b50\b", r"(iki|2) yıl|(dört|4) yarıyıl", r"koşul|2[.,]00?",
           r"tek ders", r"\b20\b", r"2[.,]50?", r"iade", r"\baltı\b|\b6\b", r"\bCC\b"]

YOK = [("Zorunlu staj kaç iş günü sürer?", "Bu üç yönetmelikte süre yazmıyor; lisans yönetmeliği Madde 39 stajın ilgili kurullarca belirlenen esaslara göre yapılacağını söyler."),
       ("Yemekhanede öğle yemeği kaç lira?", "Belgelerde hiç geçmiyor.")]
MADDE_NO = [("Lisans yönetmeliğinin 36. maddesi neyi düzenler?", L, "Madde 36", "Tek ders sınavını.", "En az 2.00 GNO’ya sahip olan ve staj hariç en fazla bir dersten FF veya FD ile başarısız olan")]


def dogrula(t, hatalar):
    soru, belge, madde, cevap, alinti = t[:5]
    m = io.open(KOK / "belgeler" / belge, encoding="utf-8").read()
    if m.count(alinti) != 1:
        hatalar.append(f"alıntı {m.count(alinti)} kez geçiyor: {soru} | {alinti}"); return None
    onceki = re.findall(r"(?m)^(GEÇİCİ |EK )?MADDE\s*(\d+)", m[:m.index(alinti)])
    gercek = ("Geçici " if onceki[-1][0].startswith("GEÇ") else "") + "Madde " + onceki[-1][1] if onceki else None
    if gercek != madde:
        hatalar.append(f"madde uyuşmuyor ({madde} yazılmış, metinde {gercek}): {soru}"); return None
    d = {"soru": soru, "belge": belge, "madde": madde, "cevap": cevap, "alinti": alinti}
    if len(t) > 5: d["tur"] = t[5]
    return d


def main():
    hatalar = []
    out = {"aciklama": "Hafta 8 altın soru seti. 'alinti' belgede birebir ve tek kez geçer; doğru parça, bu alıntının başladığı yeri içeren parçadır. İlk 12 soru çekirdek settir (lab bunu kullanır). Çekirdek 12 sorunun cevabı 21.12.2026'da madde metniyle ve PDF'le karşılaştırıldı; kalan 88 cevap da aynı gün tek tek madde metniyle karşılaştırıldı.",
           "cekirdek": len(CEKIRDEK),
           "sorular": [dogrula(t, hatalar) for t in CEKIRDEK + EK],
           "madde_no": [dogrula(t, hatalar) for t in MADDE_NO],
           "belgede_yok": [{"soru": s, "not": n} for s, n in YOK]}
    if not hatalar:
        for d, k in zip(out["sorular"], ANAHTAR, strict=False):
            d["anahtar"] = k
            if not re.search(k, d["cevap"], re.I): hatalar.append("anahtar beklenen cevapta yok: " + d["soru"])
    sorular = [t[0] for t in CEKIRDEK + EK]
    for s in set(sorular):
        if sorular.count(s) > 1: hatalar.append("aynı soru iki kez: " + s)
    if hatalar:
        print("\n".join("✕ " + h for h in hatalar)); raise SystemExit(1)
    (KOK / "sorular.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    say = lambda b: sum(x["belge"] == b for x in out["sorular"])
    print(f"✔ {len(out['sorular'])} soru (lisans {say(L)}, yaz {say(Y)}, lisansüstü {say(U)})")
    from collections import Counter
    print("  türler:", dict(Counter(x["tur"] for x in out["sorular"])))


if __name__ == "__main__":
    main()
