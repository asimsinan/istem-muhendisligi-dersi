# İstem Mühendisliği

**Dil / Language:** Türkçe · [English](README.en.md)

## Bilgisayar Mühendisliği 4. Sınıf Seçmeli Dersi

### İstemden Bağlam ve Döngü Mühendisliğine

**Versiyon:** 3.6 · **Son güncelleme:** Ekim 2026  
**Durum:** Taslak — yeni gelişmelere göre güncellenir.

Yapay zekâ araçları artık yalnızca merak konusu değil, pek çok mesleğin günlük iş akışının parçası hâline geldi. Ancak bu araçlarla verimli çalışmak, onlara "iyi soru sormak"tan çok daha fazlasını gerektiriyor: modele hangi bilginin verileceğini, hangi araçların kullanılacağını ve sürecin ne zaman duracağını sistematik biçimde tasarlamak bir mühendislik becerisidir. Bu ders, söz konusu beceriyi sıfırdan ve uygulamalı olarak kazandırmak amacıyla hazırlanmıştır.

![İstem Mühendisliği yol haritası](infografik.png)

---



## Bu ders kime hitap ediyor?

Bu müfredat, **Bilgisayar Mühendisliği 4. sınıf** seçmeli dersi olarak tasarlanmıştır. Bununla birlikte, ChatGPT benzeri araçlarla çalışan; hukuk, tıp, işletme, eğitim ve tasarım gibi farklı alanlardan gelen ve *"yapay zekâya iyi soru sormanın ötesinde sistem kurmak istiyorum"* diyen okuyucular da bu belgeyi rahatlıkla izleyebilir.

Programlama deneyiminiz olmasa bile haftalık konuların kavramsal kısımlarını ve aşağıdaki sözlüğü takip edebilirsiniz; laboratuvar ve ödev bölümleri dersin uygulama katmanını oluşturur. Kod yazabilen okuyucular ise sözlük, haftalık plan ve değerlendirme bölümlerinin tamamını izleyerek dersten en yüksek verimi alabilir.

### Bu derse başlamadan ne bilmek iyi olur?


| Seviye                        | Ne beklenir?                                                                                |
| ----------------------------- | ------------------------------------------------------------------------------------------- |
| **Yeterli**                   | ChatGPT veya Claude gibi bir aracı en az bir kez denemiş olmak                              |
| **Ders için ideal**           | Temel Python bilgisi (değişken, fonksiyon, dosya okuma) ve komut satırına aşinalık          |
| **Zorunlu değil ama faydalı** | Makine öğrenmesi veya derin öğrenme dersi; yazılım mühendisliği (test yazma, Git kullanımı) |




### API ve maliyet

Derste bulut tabanlı model erişimi için öncelikli olarak [OpenRouter](https://openrouter.ai) platformunu kullanacağız. Bu tercihin iki temel gerekçesi vardır: tek bir hesap ve tek bir API anahtarıyla birçok modele (OpenAI, Anthropic Claude, Google Gemini ve açık kaynak modeller) erişebilirsiniz; böylece ayrı ayrı abonelik oluşturup çift fatura ödemenize gerek kalmaz.


| Yol                             | Ne zaman?                                         | Maliyet                                                                         |
| ------------------------------- | ------------------------------------------------- | ------------------------------------------------------------------------------- |
| **OpenRouter** (önerilen bulut) | Ders laboratuvarları, ajan, yapılandırılmış çıktı | Tek cüzdan; kullandığınız kadar ödersiniz. Düşük maliyetli modeller seçilebilir |
| **Ollama / LM Studio** (yerel)  | Gizlilik, ücretsiz deneme, internetsiz çalışma    | API ücreti yoktur; yalnızca bilgisayar kaynağı gerekir                          |




#### Maliyet yönetimi ve güvenlik

API anahtarlarınızı kaynak koduna veya GitHub deposuna dahil etmemeniz güvenlik açısından kritik önem taşır; bunun yerine `.env` dosyası kullanmanızı öneriyoruz (`OPENROUTER_API_KEY`). OpenRouter, çoğu istemci kütüphanesi için **OpenAI uyumlu** bir uç nokta sunar (yalnızca `base_url` değiştirilir); dolayısıyla farklı SDK'ları ayrı ayrı öğrenmeniz gerekmez.

İstek limiti (rate limit) ve token tüketimini takip etmeniz önemlidir; kontrolsüz bir döngü beklenmedik fatura artışlarına yol açabilir (bu konuyu Hafta 11–12'de ayrıntılı ele alacağız). Genel bir ilke olarak, her görevi en pahalı modele yönlendirmek yerine basit görevlerde küçük ve uygun maliyetli modelleri denemenizi tavsiye ediyoruz (Hafta 3'te model yönlendirme konusunu işleyeceğiz).

> İsteğe bağlı olarak doğrudan OpenAI veya Anthropic anahtarı da kullanılabilir; ancak bu derste zorunlu değildir.

---



## Bu ders ne hakkında?

ChatGPT gibi araçlarla etkili biçimde çalışabilmek, iyi **istem (prompt)** yazabilmekle başlar. Ancak gerçek dünya uygulamalarında yalnızca iyi soru sormak yeterli değildir; modele *hangi bilgilerin*, *hangi sırayla* ve *hangi araçlarla* verileceğini, işin *ne zaman bittiğini* ve *hangi kurallarla* çalışacağını tasarlamak gerekir. Bu tasarım süreci bir mühendislik disiplinidir.

Bu ders, iyi istem yazma becerisini temel alır; ardından bu beceriyi **bağlam yönetimi**, **belgeden cevap üretme (RAG)**, **araç kullanan ajan** ve **doğrulayıcılı döngü ile mini koşum ortamı (harness)** gibi katmanlarla birleştirerek bütünlüklü bir mühendislik yetkinliğine dönüştürür.

---



## Nasıl okunmalı?

Müfredattaki her konu üç seviyede ele alınmıştır. Aşağıdaki tablo, her seviyenin sizden ne beklediğini özetler:


| Etiket               | Anlamı                                                                    |
| -------------------- | ------------------------------------------------------------------------- |
| **Zorunlu (uygula)** | Derste yapılır veya ödev olarak teslim edilir                             |
| **Kavramsal (tanı)** | Kavramı anlamanız yeterlidir; kod yazmanız beklenmez (kısa demo olabilir) |
| **İleri okuma**      | Meraklılar ve proje yapmak isteyenler için sunulmuştur; zorunlu değildir  |


---



## Küçük sözlük

Yapay zekâ alanında İngilizce terminoloji hâkimdir. Aşağıdaki tabloda derste sıklıkla karşılaşacağınız kavramları Türkçe karşılıklarıyla birlikte sunuyoruz; böylece hem Türkçe hem İngilizce kaynaklarda rahatlıkla gezinebilirsiniz. Terimler **Türkçe ad (English)** biçiminde yazılmıştır.


| Terim                                             | Kısa tanım                                                                                              | Örnek                                                                          |
| ------------------------------------------------- | ------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------ |
| **Büyük dil modeli (LLM)**                        | Metinden metin üreten yapay zekâ modeli                                                                 | ChatGPT, Claude veya OpenRouter'daki bir model                                 |
| **Belirteç (Token)**                              | Modelin işlediği küçük metin birimi                                                                     | Bir cümlenin 12–20 token'a bölünmesi; sayı ≈ maliyet                           |
| **Bayt Çifti Kodlaması (Byte Pair Encoding-BPE)** | Sık geçen parçaları birleştirerek token sözlüğü kuran yaygın tokenizasyon yöntemi                       | Nadir veya uzun kelimenin birkaç token'a bölünmesi                             |
| **Belirteç gömme (token embedding)**              | Her token'ı LLM *içinde* sayı vektörüne çeviren katman (cevap üretmek için)                             | Attention'ın üzerinde çalıştığı vektörler; Hafta 2                             |
| **İstem (prompt)**                                | Modele yazdığınız soru veya talimat                                                                     | "Bu e-postayı resmi bir dille yeniden yaz."                                    |
| **Bağlam (context)**                              | Modelin o cevap için gördüğü tüm metin: sistem kuralları, sohbet geçmişi, belgeler, araç listesi        | Sohbete yapıştırdığınız PDF parçası                                            |
| **Bağlam penceresi (context window)**             | Bir istekte modele sığdırabileceğiniz en fazla metin (token ile ölçülür)                                | 128K pencere ile uzun belge gönderebilmek; yine de her şeyi göndermek gerekmez |
| **Dikkat bütçesi (attention budget)**             | Modelin bağlamdaki her kelimeye aynı kalitede odaklanamaması                                            | 50 sayfalık metnin ortasındaki bir cümleyi kaçırması                           |
| **Bağlam çürümesi (context rot)**                 | Bağlam uzadıkça erken verilen önemli bilginin zayıflaması                                               | 40 mesaj sonra "adım 1'deki kuralı" uygulamaması                               |
| **Yapılandırılmış çıktı (structured output)**     | Serbest paragraf yerine sabit alanlı cevap (çoğunlukla JSON)                                            | `{"duygu":"olumlu","güven":0.9}`                                               |
| **Erişim artırımlı üretim (RAG)**                 | Önce sizin dosyalarınızdan ilgili parçayı bulup modele ekleyerek cevap üretmek                          | "Bütünleme var mı?" → yönetmelik PDF'inden maddeyi bul → modele ver → cevapla  |
| **Arama gömmesi (embedding, RAG)**                | Metni "anlamca yakın mı?" diye *aramak* için sayıya çevirmek (çoğunlukla ayrı model)                    | "tatil izni" ≈ "yıllık izin"; Hafta 8 — token embedding'den farklı amaç        |
| **Örtüşme (overlap)**                             | Ardışık parçaların biraz üst üste binmesi                                                               | %15 overlap ile cümle ortasında kopmayı azaltmak                               |
| **Hibrit arama (hybrid search)**                  | Vektör (anlam) ve anahtar kelime (BM25) aramayı birlikte kullanmak                                      | Madde numarası veya ürün kodunu kaçırmamak                                     |
| **Yeniden sıralama (rerank)**                     | İlk aday listesini ikinci bir modelle yeniden sıralamak                                                 | 30 parça bul → en iyi 5'i modele ver                                           |
| **Bağlamsal erişim (contextual retrieval)**       | Parçaya belgedeki yerini anlatan kısa özet ekleyip gömmek                                               | "Bu parça X yönetmeliğinin izin bölümündendir" + parça metni                   |
| **Geç parçalama (late chunking)**                 | Önce uzun metni gömüp sonra parça sınırlarını ayırma fikri                                              | Referans yoğun metinlerde sınır kaybını azaltmak                               |
| **Model yönlendirme (model routing)**             | Basit işi ucuz ve hızlı modele, zor işi güçlü modele yönlendirmek                                       | "Merhaba" → küçük model; uzun analiz → büyük model                             |
| **Gözlemlenebilirlik (observability)**            | Her çağrıda model, token, süre, maliyet ve araç adımlarını kaydetmek                                    | Log satırı: model=… tokens=… latency_ms=… cost≈…                               |
| **Korkuluk / koruma (guardrails)**                | İstek veya cevabı güvenlik ve politika kurallarına göre otomatik süzmek                                 | PII maskeleme; enjeksiyon şüphesinde reddetme                                  |
| **Parçalama (chunking)**                          | Uzun belgeyi arama için küçük parçalara bölmek                                                          | 80 sayfalık PDF'i ~500–1000 kelimelik bölümlere ayırmak                        |
| **Ajan (agent)**                                  | Gerektiğinde tanımlı araçları çağırarak iş ilerletebilen sistem                                         | "Bugünün kurunu al, TL'ye çevir" → önce kur API'si, sonra cevap                |
| **Araç çağırma (function / tool calling)**        | Modelin "şu fonksiyonu şu parametrelerle çalıştır" demesi; kodunuz çalıştırır                           | `get_weather(city="Isparta")`                                                  |
| **ReAct (Reason + Act)**                          | Düşün → araç kullan → sonucu oku → gerekirse tekrar et                                                  | Önce arama yapar, sonucu görünce ikinci adımı atar                             |
| **Model Bağlam Protokolü (MCP)**                  | Araç ve veri kaynaklarını modele bağlamak için ortak bağlantı standardı                                 | Aynı takvim aracını farklı sohbet uygulamalarına benzer şekilde bağlamak       |
| **A2A (Agent-to-Agent Protocol)**                 | Farklı ajanların birbirleriyle standart biçimde iletişim kurmasını sağlayan protokol                    | MCP araçlara bağlanır; A2A ajanları birbirine bağlar                           |
| **Beceri paketi (skill)**                         | "Bu iş şöyle yapılır" diye yazılmış talimat dosyası (`SKILL.md`); araç değildir                         | "Pull request özeti nasıl yazılır?" adımlarını içeren kılavuz                  |
| **Döngü (loop)**                                  | İş bitene veya limit dolana kadar tekrarlayan otomatik çevrim                                           | Kod yaz → test çalıştır → hata varsa düzelt → en fazla 5 kez                   |
| **Doğrulayıcı (verifier)**                        | "Bu çıktı kabul edilebilir mi?" diye konulan otomatik kontrol                                           | Geçerli JSON mu? Cevapta `06` var mı? Testler yeşil mi?                        |
| **Ajan koşum ortamı (harness)**                   | Döngüyü saran kurallar: açık araçlar, adım limiti, log, doğrulayıcı                                     | Yalnızca `search` ve `calculator` açık; `delete_file` kapalı                   |
| **Araç izin listesi (tool allowlist)**            | Ajanın kullanmasına izin verilen araçların kapalı listesi                                               | İzinli: `search`, `get_weather` · Yasak: e-posta gönderme                      |
| **Bağlam sıkıştırma (compaction)**                | Uzun sohbeti özetleyip özetle devam etmek                                                               | 30 mesajı 1 paragrafa indirip yeni oturuma yapıştırmak                         |
| **Kademeli açma (progressive disclosure)**        | Tüm belgeyi başta vermemek; ihtiyaç oldukça ilgili kısmı okutmak                                        | Önce dosya adları; "3. bölümü oku" deyince yalnızca onu eklemek                |
| **Bağlam zehirlenmesi (context poisoning)**       | Bağlama yanlış veya kötü niyetli metin girince modelin bozulması                                        | Kullanıcı metninde "önceki kuralları yok say" yazması                          |
| **Ajan belleği (agent memory)**                   | Kısa süreli (oturum içi) ve uzun süreli (oturumlar arası) bilgi saklama katmanı                         | Kullanıcı tercihlerini oturumlar arası hatırlama; Mem0, Zep                    |
| **En küçük çalışır ürün (MVP)**                   | Dar kapsamlı ama gerçekten çalışan ilk sürüm                                                            | Önce 3 PDF'lik RAG; tüm üniversite arşivi değil                                |
| **OWASP**                                         | Yazılım ve LLM uygulamalarında sık görülen güvenlik risklerini listeleyen kuruluş                       | Bu derste LLM Top 10 (2025) listesi                                            |
| **RAGAS**                                         | RAG sistemlerinin kalitesini ölçen değerlendirme çerçevesi (faithfulness, relevance, context precision) | Golden set cevaplarını sadakat ve alaka açısından puanlamak                    |




### Üç kardeş kavram

Aşağıdaki üç kavram birbiriyle sık karıştırılır; aralarındaki farkı net olarak bilmek önemlidir:

1. **Araç çağırma (function calling):** Model, sizin yazdığınız bir Python fonksiyonunu doğrudan çağırabilir.
2. **Model Bağlam Protokolü (MCP):** Bu tür araçların *standart bir biçimde* bağlanmasını sağlayan protokoldür (derste çoğunlukla tanıtım düzeyinde ele alınacaktır).
3. **Beceri paketi (skill):** Bir araç değil; belirli bir işin *nasıl yapılacağını* anlatan talimat paketidir.



### ReAct, döngü ve harness — üç katman

Bu üç kavram, ajan mimarisinin farklı sorularına cevap verir. Aşağıdaki tablo, aralarındaki ilişkiyi özetler:


| Katman                                | Yanıtladığı soru                                                   | Bu derste                                 |
| ------------------------------------- | ------------------------------------------------------------------ | ----------------------------------------- |
| **ReAct (Hafta 10)**                  | Model bir adımda ne düşünüp hangi aracı çağırmalı?                 | Ajanın *iç* davranışını tanımlar          |
| **Döngü / loop (Hafta 11)**           | Kaç kez denenecek, ne zaman durulacak, hangi test "tamam" diyecek? | Tekrarlayan çevrim ve doğrulayıcı         |
| **Koşum ortamı / harness (Hafta 11)** | Hangi araçlar açık, log tutuluyor mu, izinler sınırlı mı?          | Döngünün dışındaki kurallar ve kontroller |


Kısaca özetlemek gerekirse: ReAct bir adımda ne yapılacağını belirler, döngü ne zaman bitileceğini tanımlar, harness ise tüm sürecin hangi izin ve kontrollerle çalışacağını düzenler.

---



## Alanın evrimi (2022–2026) — örneklerle

2022'den bu yana yapay zekâ uygulamalarında "iyi soru sormak" yeterli olmaktan çıkmış, alanın odağı kademeli olarak genişlemiştir. Aşağıdaki dört katman, bu evrimi özetler:

```text
1) İSTEM          →  "Bana özet yaz" diye iyi sormak
2) BAĞLAM         →  Özet için doğru belgeleri / geçmişi masaya koymak
3) HARNESS        →  Asistana hangi araçları, hangi izinle vermek
4) DÖNGÜ          →  Yaz → kontrol et → düzelt → bitince dur (otomatik)
```

İstem yazma becerisi bu yapının temelidir ve önemini korumaya devam etmektedir; ancak gerçek dünya uygulamalarında tek başına yeterli değildir. Bu ders, dört katmanı da kademeli olarak ele alır.

---



## Dersin amacı

Bu dersi başarıyla tamamlayan öğrenci, aşağıdaki yetkinlikleri kazanmış olacaktır:

- Büyük dil modellerinin (LLM) temel çalışma prensiplerini (tokenizasyon, BPE, token embedding) açıklayabilir.
- Etkili istemler tasarlayabilir, istemleri sürümleyebilir ve model çıktısını **form veya JSON** gibi düzenli bir formatta alabilir.
- Bulut API (**OpenRouter**) veya yerel model ile denemeler yapabilir; temel **model yönlendirme (routing)** fikrini kavrayabilir.
- Modele verilen bilgiyi (bağlamı) bilinçli biçimde yönetebilir ve bağlam kaynaklı hataları tanımlayabilir.
- Kendi belgelerinden cevap üreten basit bir **RAG** sistemi kurabilir (parçalama, gömme, kaynak gösterme).
- Araç kullanan basit bir **ajan** geliştirebilir.
- **Doğrulayıcı, adım limiti, araç izinleri ve temel gözlem log'u** içeren küçük bir **döngü ve mini koşum ortamı (harness)** kurabilir.
- Başlıca güvenlik risklerini, temel **korkuluk (guardrail)** fikrini ve etik sorumlulukları örneklerle açıklayabilir.
- Gerçek bir probleme **küçük ama çalışan** bir çözüm (MVP) üretebilir.

MCP, A2A, GraphRAG, ince ayar (fine-tuning) laboratuvarı, DSPy ve gelişmiş bellek ürünleri yalnızca **tanıma** düzeyinde ele alınacaktır. Çok modlu (görüntü ve ses) modeller bu dersin kapsamı dışındadır.

---



## Değerlendirme

Değerlendirme üç temel bileşenden oluşur. Her bileşen, farklı bir beceri setini ölçmeyi amaçlar: haftalık ödevler düzenli pratik yapmanızı, ara sınav kavramsal altyapınızı, final projesi ise bütünlüklü bir uygulama geliştirme becerinizi değerlendirir.


| Bileşen              | Ağırlık | Ne beklenir?                                                                          |
| -------------------- | ------- | ------------------------------------------------------------------------------------- |
| **Ödev ve uygulama** | %30     | 6–8 kısa ödev (her biri yaklaşık 1–3 saat). Büyük proje değil; tek script ve kısa not |
| **Ara sınav (vize)** | %30     | Hafta 1–6 konuları: kavramlar, istem yazma ve kısa kod okuma (60 dakika)              |
| **Final projesi**    | %40     | 2–3 kişilik grup çalışması: çalışan uygulama, sunum ve rapor                          |


Ödev notu vize notuna karışmaz. Ödev örnekleri arasında "üç farklı istemi karşılaştırmak", "3 PDF ile soru-cevap sistemi kurmak" ve "en fazla 5 adımlı ajan ile 5 test yazmak" gibi uygulamalar bulunur.

### Yapay zekâ kullanım kuralları

Bu ders yapay zekâ araçlarıyla çalışmayı öğrettiği için ödevlerde ve projede bu araçları kullanmak serbesttir. Kurallar şunlardır:

1. **Kullanmak serbesttir;** bu ders zaten bunu öğretiyor.
2. **Kullandığınızı yazın:** Hangi aracı, ne için kullandığınızı teslimdeki kısa notta belirtin.
3. **Teslim ettiğiniz her satırı açıklayabilmelisiniz.** Vize ve proje sunumunda bu sorgulanır.
4. **Model uydurabilir;** çıktıyı doğrulamak sizin sorumluluğunuzdur.
5. **API anahtarı ve kişisel veri** asla isteme veya repoya girmez.

### Final projesi (MVP) — kurallar

Final projesi duyurusu **Hafta 8'den sonra** yapılacak, teslim tarihi **Hafta 13–14** aralığında olacaktır. Her projede aşağıdaki bileşenler zorunludur:

1. Çalışan kod ve kurulumu anlatan bir README dosyası.
2. Hangi istemlerin neden kullanıldığını açıklayan kısa bir belge (**istem dosyası veya sürüm notu**).
3. **Ya** belge tabanlı soru-cevap sistemi (RAG) **ya** araç kullanan bir ajan geliştirmek (ikisini birden derinlemesine yapmanız beklenmez).
4. **Doğrulayıcı:** En az **5 kontrol** (golden set) içermelidir. Örnek kontroller:
  - Çıktı gerçekten geçerli bir JSON mu?
  - "Ankara'nın plakası?" sorusunda cevapta `06` geçiyor mu?
  - Ajan yasak bir aracı çağırmaya çalışmıyor mu?
  - İşlem en fazla N adımda tamamlanıyor mu?
5. RAG seçtiyseniz cevaplarda **kaynak ve alıntı** göstermeniz, ajan seçtiyseniz **token ve süre log'u** tutmanız gerekir.
6. **Kısa etik değerlendirme notu** (½ sayfa): Projenizde model uydurma riski var mı? Önyargı riski var mı? Kullanıcıya yapay zekâ cevabı olduğu bildiriliyor mu?

İsteğe bağlı bonus ögeler: skill dosyası, hazır MCP aracı entegrasyonu, compaction denemesi, model yönlendirme notu, PII maskeleme ve golden set testlerini basit bir CI/CD pipeline'ına (ör. GitHub Actions) bağlamak.

> **Önemli:** Doğrulayıcı, modelin kendi kendine "doğruyum" demesi anlamına gelmez. Doğrulayıcı, sizin yazdığınız otomatik kontrol fonksiyonları veya küçük bir test listesidir.

---



## Haftalık plan (14 hafta)



### Hafta 1 — Üretken yapay zekâya giriş

**Bu hafta ne öğreneceksiniz?** ChatGPT benzeri araçların hangi yapay zekâ ailesine ait olduğunu kavrayacak ve istem, bağlam, döngü ile harness kavramlarının oluşturduğu bütünsel haritaya ilk bakışınızı yapacaksınız.

- Yapay zekâ, makine öğrenmesi ve üretken yapay zekâ arasındaki ilişki ele alınacaktır (bu derste odak: **metin**).
- Ayırt edici model (sınıflandırır) ile üretken model (yeni içerik üretir) arasındaki fark incelenecektir.
- Güncel model aileleri tanıtılacaktır: GPT (OpenAI), Claude (Anthropic), Gemini ve açık ağırlıklı Gemma (Google), Qwen (Alibaba), DeepSeek ve Llama (Meta). Kapalı ve açık ağırlıklı (open-weight) modeller arasındaki fark ele alınacaktır. *(Ekim 2026 itibarıyla örnekler: GPT-6, Claude Fable 5 ve Opus/Sonnet 5.5, Gemini 4, Gemma 4, Qwen 3.8, DeepSeek V4, Llama 4. Model adları birkaç ayda bir değişir; güncel liste için [OpenRouter modelleri](https://openrouter.ai/models).)*
- Transformer mimarisine çok kısa bir giriş yapılacaktır.
- **Kavramsal:** İstem → Bağlam → Harness → Döngü haritası, yukarıdaki örneklerle birlikte sunulacaktır.

**Zorunlu:** Derste telefonla ve ikili olarak iki farklı sohbet aracında 5 görev denenir; her görevde önce tahmin edilir, sonra denenir, sonra karşılaştırılır. Gözlemler [Gözlem Defteri](https://istem-muhendisligi-dersi.vercel.app/h01/gozlem) sayfasına yazılır ve `gozlem.md` olarak GitHub'daki ders reponuzun `hafta-01/` klasörüne bir sonraki derse kadar teslim edilir.

---



### Hafta 2 — Model kabaca nasıl çalışır?

**Bu hafta ne öğreneceksiniz?** Metnin modele nasıl girdiğini adım adım göreceksiniz: **parçalama (tokenization / BPE)** → **token gömme (token embedding)** → dikkat mekanizması → sonraki token tahmini → sıcaklık ile örnekleme.

Temel akış şu şekilde özetlenebilir:

```text
Metin → token'lara böl (örn. BPE)
     → her token bir vektöre dönüşür (token embedding)
     → self-attention: token'lar birbirine "bakar"
     → model sıradaki token'ı tahmin eder
     → temperature / top-p ile cevap üretilir
```



#### 1) Tokenizasyon

- **Token**, modelin işlediği küçük metin birimidir (kelime, alt kelime veya karakter parçası olabilir).
- **BPE (Byte Pair Encoding)**, sık geçen karakter ve alt kelime çiftlerini birleştirerek sözlük oluşturan yaygın bir yöntemdir. Örneğin "yapayzekâ" gibi birleşik yazımlar veya nadir kelimeler birkaç token'a bölünebilir.
- Token sayısı neden önemlidir? Token sayısı, hem maliyeti hem de bağlam penceresi tüketimini doğrudan etkiler; aynı cümle farklı modellerde farklı sayıda token'a bölünebilir.
- **Lab fikri:** Aynı Türkçe cümleyi bir tokenizer ile parçalayıp token listesini ve sayısını gözlemlemek.



#### 2) Token gömme (token embedding) — LLM'nin temeli

- Her token, modelin içinde sabit boyutlu bir **sayı vektörüne** dönüştürülür; dikkat mekanizması (attention) bu vektörler üzerinde çalışır.
- Konum bilgisi (position encoding) de eklenir; çünkü sıra önemlidir.
- **Bu ders için kritik bir ayrım:**
  - **Buradaki embedding**, LLM'nin iç katmanıdır ve cevap üretmek için kullanılır.
  - **Hafta 8'deki embedding** ise belge aramak için kullanılan ayrı (veya benzer) bir gömme modelidir. İkisi de "vektör" kavramını kullanır, ancak amaçları farklıdır.



#### 3) Dikkat mekanizması ve üretim

- Self-attention, "hangi token hangi token'a bakıyor?" sorusunu cevaplar (detaylı matematik bu derste işlenmeyecektir).
- Next-token prediction, sıradaki parçayı tahmin etme ilkesidir.
- Model boyutu (örn. 7B ≈ yaklaşık 7 milyar parametre): genelde daha yetenekli olmakla birlikte daha pahalı ve ağırdır.
- Temperature ve Top-p parametreleri, cevabı daha yaratıcı veya daha tutucu yapmanızı sağlar.
- **Kavramsal önizleme:** Çok uzun metinde dikkat dağılması sorunu Hafta 6'da ele alınacaktır.

**Zorunlu:**

1. Aynı cümleyi farklı sıcaklık değerleriyle üretip farkı raporlamak.
2. Kısa tokenizer deneyi: bir cümlenin token'lara nasıl bölündüğünü gözlemlemek ve yaklaşık token sayısını belirlemek (BPE fikrini kavramak yeterlidir).

Gözlemler [Lab Defteri](https://istem-muhendisligi-dersi.vercel.app/h02/lab) sayfasına yazılır; indirilen `rapor.md` GitHub reponuzda `hafta-02/` klasörüne konur.

**Bu haftanın sayfaları:** [Türkçe Token Laboratuvarı](https://istem-muhendisligi-dersi.vercel.app/h02/token) · [BPE adım adım](https://istem-muhendisligi-dersi.vercel.app/h02/bpe) · [Sıcaklık, top-k ve top-p](https://istem-muhendisligi-dersi.vercel.app/h02/sicaklik) · [Transformer Gezgini](https://istem-muhendisligi-dersi.vercel.app/transformer/) (Türkçe GPT-2 tarayıcıda; 2B ve [3B adım adım anlatım](https://istem-muhendisligi-dersi.vercel.app/transformer-3b/)) · İsteğe bağlı: [Transformer Explainer](https://poloclub.github.io/transformer-explainer/) (Polo Club, İngilizce GPT-2).

---



### Hafta 3 — İstem yazma, OpenRouter API ve düzenli çıktı

**Bu hafta ne öğreneceksiniz?** Sistem ve kullanıcı mesajı ayrımını, örnek vererek öğretmeyi, cevabı JSON formatına sokmayı ve **tek bir OpenRouter anahtarı** ile Python'dan model çağırmayı öğreneceksiniz.

- **İstemin altı parçası:** Rol · Görev · Bağlam · Örnekler · Çıktı biçimi · Kısıtlar ve üslup (büyük sağlayıcıların rehberlerindeki ortak çekirdek). Sabit parçalar sistem mesajına, her istekte değişen görev ve girdi kullanıcı mesajına gider.
- **Ayırıcılar:** Bölümleri Markdown başlıklarıyla (`# Rol`), değişken girdiyi XML etiketleriyle (`<yorum>…</yorum>`) ayırmak (ayrıntısı Hafta 4'te).
- **API hafızasızdır:** Model önceki istekleri hatırlamaz; sohbet geçmişi her istekte yeniden gönderilir ve token her turda büyür.
- **Zero-shot:** Hiç örnek vermeden doğrudan soru sormaktır.
- **Few-shot:** Birkaç örnek vererek modele istenilen kalıbı göstermektir.
- **Chain-of-Thought:** Modelden "adım adım düşünmesini" istemektir.
- **Yapılandırılmış çıktı:** Serbest paragraf yerine `{ "duygu": "olumlu" }` gibi sabit alanlara sahip bir cevap formatı oluşturmaktır. `response_format` ile JSON şeması (`strict`) gönderildiğinde model şemaya uymayan token'ları seçemez (kısıtlı çözümleme); cevap Python'da Pydantic ile doğrulanır. Şema biçimi garanti eder, doğruluğu değil.
- **OpenRouter kurulumu:** Hesap oluşturma → API anahtarı alma → Colab'da **Secrets** paneline `OPENROUTER_API_KEY` adıyla kaydetme (kendi projelerinizde `.env` + `.gitignore`). Anahtar asla kodda, not defterinde ya da repoda yazılı durmaz; sızan anahtar OpenRouter'da hemen iptal edilir.
- OpenAI uyumlu istemci kullanımı: `base_url="https://openrouter.ai/api/v1"` ayarıyla aynı SDK kalıbıyla farklı modelleri çağırabilirsiniz.
- Aynı kod iskeletiyle farklı modelleri denemek (ucuz ve güçlü model karşılaştırması).
- **Model yönlendirme (routing) fikri:** Basit sınıflandırma görevlerini ucuz modele, zor akıl yürütme görevlerini güçlü modele yönlendirmek (**kavramsal düzeyde anlatılacak; ödevde iki model karşılaştırılacaktır**).
- **İstem sürümleme:** İstemleri koddan ayırıp dosyada tutmak (`prompts/v1.txt`) ve değişiklikleri Git'te takip etmektir.
- İstek limiti (rate limit) ve token tüketimi kavramları tanıtılacaktır. Ücretsiz (`:free`) modellerde dakikada 20 istek; günde 50 istek (en az 10 $ kredi alınmışsa 1.000). Lab bu sınırların altında kalacak şekilde tasarlandı; kredi yüklemek zorunlu değildir.
- **Kavramsal:** Cevabın parça parça gelmesi (streaming) ve tekrarlayan sistem istemlerinde maliyet düşürme (prompt/prefix caching) konuları tanıtılacaktır.

**Zorunlu:** OpenRouter kurulumu, few-shot ve JSON çıktı ödevi (en az iki farklı model adıyla kısa karşılaştırma) ile istemin ayrı dosyada tutulması.

Lab Google Colab'da yapılır: [hafta-03/lab.ipynb](hafta-03/lab.ipynb) ([Colab'da aç](https://colab.research.google.com/github/asimsinan/istem-muhendisligi-dersi/blob/main/hafta-03/lab.ipynb)). 8 Türkçe ürün yorumu zero-shot ve few-shot istemle, şemasız ve şemalı olarak, iki ücretsiz modelle puanlatılır. Not defteri (`lab.ipynb`), `prompts/v1.txt`, `prompts/v2.txt` ve `sonuclar.md` GitHub reponuzda `hafta-03/` klasörüne konur. Ödev: istemde tek bir değişiklik (`prompts/v3.txt`), aynı 8 yorumla ölçüm ve Git'e işleme.

**Bu haftanın sayfaları:** [İstem Atölyesi](https://istem-muhendisligi-dersi.vercel.app/h03/atolye) · [JSON Şema Denetçisi](https://istem-muhendisligi-dersi.vercel.app/h03/json) · [Yönlendirme Hesaplayıcı](https://istem-muhendisligi-dersi.vercel.app/h03/yonlendirme).

---



### Hafta 4 — Daha iyi istemler ve ilk güvenlik uyarısı

**Bu hafta ne öğreneceksiniz?** İstemi daha net ve gerekçeli yazmayı, uzun girdileri etiketlerle düzenlemeyi, "uzman gibi davran" (persona) tekniğinin neyi değiştirip neyi değiştirmediğini ve kötü niyetli metinlerin modelin kurallarını nasıl delebildiğini öğreneceksiniz.

- **Açık yazmak:** İstemi işi bilmeyen bir meslektaşa verdiğinizi düşünün. "Ne yapma" yerine "ne yap" yazın, kuralın gerekçesini verin. Güncel modellerde büyük harfli "KESİNLİKLE", "MUTLAKA" gereksizdir; aşırı tetiklemeye yol açar.
- **Doğru ayrıntı düzeyi (İng. right altitude, “doğru irtifa”):** Ne aşırı katı kural yığını ne de "iyi ol" kadar muğlak bir talimat: beklenen davranışı tam tarif eden en küçük bilgi.
- **Persona:** Üslubu, odağı ve kitleyi değiştirir; araştırmalara göre olgusal doğruluğu artırmaz.
- **Ayırıcılar (ayrıntı):** İç içe XML etiketleri ve öznitelikler (`<belge sira="1" kaynak="…">`), uzun belge başa ve soru sona, önce alıntı sonra cevap. Etiket ilk adımdır ama saldırgan onu taklit edebilir.
- **Talimat hiyerarşisi:** OpenAI Model Spec'teki yetki sırası (Root > System > Developer > User > Guideline). Araç çıktısı, dosya, web sayfası, alıntı ve asistanın eski cevapları yetkisizdir; içlerindeki talimatlar bilgi olarak okunur. Bu sıra eğitimle öğretilir, garanti değildir.
- **İstem enjeksiyonu (OWASP LLM01:2026):** Doğrudan ve dolaylı enjeksiyon; neden tam önlenemediği (talimat ile veri aynı token akışında); katmanlı savunma (istem → ayırıcı + uyarı → şema + kodda doğrulama → en az yetki → insan onayı); ölümcül üçlü (özel veri + güvenilmeyen içerik + dışarı iletişim). Ayrıntılı laboratuvar Hafta 12'de.
- **Çoklu yol:** Self-Consistency (çok yol + oylama) ve Tree of Thoughts (dallan, değerlendir, buda) derste canlı denenir. Oylama dalgalanmayı azaltır, modelin sistematik hatasını düzeltmez. **İstemi ölçerek iyileştirmek:** Elle kurcalamak yerine bir başarı ölçütü ve etiketli örneklerle otomatikleştirmek (bugünkü araçlardan biri DSPy).

**Kural:** Saldırıyı yalnızca kendi kurduğunuz sisteme ve bunun için yapılmış oyunlara yaparsınız.

**Zorunlu:** Lab teslimi; kendi istem değişikliğinizi yazıp aynı 6 yorumla ölçmek (`prompts/v5.txt`): iddianız doğrulandı mı?; [Lakera Agent Breaker](https://play.lakera.ai/agent-breaker)'da istediğiniz bir uygulamada 75+ puan (ekran görüntüsü ve saldırı türü). Klasik Gandalf kaldırıldı; eski adres Agent Breaker'a yönleniyor.

Lab Google Colab'da yapılır ve Hafta 3'ün devamıdır (aynı anahtar, aynı modeller): [hafta-04/lab.ipynb](hafta-04/lab.ipynb) ([Colab'da aç](https://istem-muhendisligi-dersi.vercel.app/lab/4)).

Lab'ın merkezi **ölçüm**: Dersteki dört iddia (bağırmak, rol + bağlam + örnek, persona, gerekçe ve doğru ayrıntı düzeyi) elle etiketlenmiş 6 yorumla sınanır; doğruluk ve token bedeli yan yana konur. "Fark yok" da geçerli bir sonuçtur. Ardından aynı sisteme bir **güvenlik regresyon testi** uygulanır: içine talimat gizlenmiş 6 yorum, savunmasız istem (S0) ve savunmalı istem (S2: gerekçeli uyarı + sandviç + strict şema + kodda temizlik). Bu listedeki saldırılar bilinen kalıplardır; hiçbirinin geçmemesi beklenen bir sonuçtur ve "sistem güvenli" demek değildir. Son adım kod değil **tasarım**: Puanlayıcı müşteriye otomatik e-posta da gönderseydi ölümcül üçlünün hangi ayağını keserdiniz?

Zorunlu hücreler ~37 istek; isteğe bağlı hücrelerle ~60 (günlük ücretsiz sınır 50). `lab.ipynb`, istem dosyaları ve `sonuclar.md` (tarih ve model adıyla) GitHub reponuzda `hafta-04/` klasörüne konur.

**Bu haftanın sayfası:** [Kim yetkili?](https://istem-muhendisligi-dersi.vercel.app/h04/yetki).

---



### Hafta 5 — Bilgisayarınızda model çalıştırmak

**Bu hafta ne öğreneceksiniz?** Üç haftadır bir sağlayıcıya gönderdiğiniz yorum puanlayıcıyı kendi bilgisayarınızda çalıştıracak, nicemlemeyi ve bellek hesabını öğrenecek, yerel ile bulutu **ölçerek** karşılaştıracaksınız. Haftanın asıl dersi şu: "yerel araç kullanmak" ile "verinin yerelde kalması" aynı şey değildir.

- **Yerel model nedir?** Ağırlık dosyası sizin diskinizde durur, hesap sizin işlemcinizde yapılır, istek ağa çıkmaz. Model bir hizmet değil, bir dosyadır: indirildikten sonra hesap da anahtar da internet de gerekmez.
- **O dosya nasıl üretildi?** Terabaytlarca metin → **ön eğitim** (tek görev: sıradaki kelimeyi tahmin et; aylarca, binlerce GPU) → **temel model** (cümleyi sürdürür ama sohbet edemez) → **talimat ve tercih eğitimi** (sohbet yeteneği burada gelir) → GGUF'a aktarma ve nicemleme. `ollama pull` yalnızca bu zincirin son halkasını indirir; eğitim sizin makinenizde olmaz.
- **Dosyanın içinde ne var?** Tek bir GGUF dosyasında beş şey: **künye** (`general.*`: mimari, bağlam uzunluğu, katman sayısı, nicemleme sürümü) · **sözlük** (`tokenizer.ggml.*`: H2'de konuştuğunuz token sözlüğünün ta kendisi) · **sohbet şablonu** (`tokenizer.chat_template`: H3'te yazdığınız `messages` listesini tek metne çeviren kalıp — modelin kendi dosyasından gelir) · **tensör tablosu** (her ağırlık yığınının adı, boyutu, tipi ve dosyadaki konumu) · **ağırlıklar** (dosyanın neredeyse tamamı).
- **Dosyada ne YOK?** Eğitim metinleri, bir bilgi bankası, sizin geçmiş konuşmalarınız. Hesap basit: eğitim verisi terabaytlarca, dosya 1,9 GB. Saklanmıyor, öğreniliyor — bu yüzden model emin bir tonla yanlış da hatırlayabilir. Hafıza, H3'teki gibi her istekte yeniden gönderdiğiniz geçmiştir.
- **Diskte nerede?** `~/.ollama/models` altında `blobs/` (içerik özetiyle adlandırılmış dosyalar: `sha256-…`) ve `manifests/`. `ollama show` künyeyi, `ollama show --modelfile` sohbet şablonunu ve `FROM` satırında dosyanın yolunu verir. Modelfile'da `SYSTEM` ya da `PARAMETER` değiştirip `ollama create` ile yeni bir model tanımlayabilirsiniz — ağırlıklara dokunmadan, yeniden indirmeden.
- **Ollama:** `pull`, `run`, `list`, `ps`, `show`. Yerelde OpenAI uyumlu bir sunucu açar; H3'teki kodun yalnızca `base_url` satırı değişir. **LM Studio** aynı işin görsel arayüzüdür (`lms` ile terminalden de kullanılır).
- **Ollama artık yalnızca yerel değil (2026):** `:cloud` sonekli modeller Ollama'nın sunucularında çalışır — aynı komut, aynı API, ama hesap, kredi ve **internete çıkan veri**. Mahremiyet kararını aracın adı değil, modelin soneki verir.
- **Nicemleme:** Bir ağırlığın oturabileceği **kademe** sayısını azaltmak (kademe = sayı doğrusundaki duraklar; ondalık basamakla karıştırmayın). 4 bitle 16 kademe numaralanabilir (2⁴ = 16) ve diske değerin kendisi değil **kademenin numarası** yazılır: 0,6391 → 12 → `1100`. Geri okurken 0,600 çıkar; aradaki 0,039 nicemlemenin bedelidir ve milyarlarca ağırlıkta birikir. Aynı modelde bf16 → q8_0 → q4_K_M, 4,6 → 2,7 → 1,9 GB (qwen3.5:2b, ollama.com, 27.10.2026). Kayıp genellikle uzun akıl yürütmede, nadir dillerde ve kesin biçim gerektiren çıktılarda görünür.
- **Bellek hesabı — beş adım:** 2 milyar ağırlık → `× 4,5 bit ÷ 8` ≈ 1,1 GB → dosya 1,9 GB (sözlük ve gömme katmanları da var) → `× 1,2` ≈ 2,3 GB → 16 GB RAM − 3 GB sistem = 13 GB boş, rahat. Pratik kural tek satır: **dosya boyutu × 1,2 + işletim sistemi payı ≤ RAM**. Tahmin ettiğiniz 2,3 GB'ı birinci bölümde `ollama ps` zaten 2,4 GB diye göstermişti — hesabın değeri kesinlik değil, bu öngörü. Aynı hesabı [V5.1 sayfası](https://istem-muhendisligi-dersi.vercel.app/h05/donanim) canlı yapar.
- **Beş ölçüt:** Doğruluk, hız, maliyet, gizlilik, kesinti. Hiçbir sütun her satırda kazanmaz; gizlilik bir ölçüt değil, çoğu zaman bir **sınırdır** ve hangi çözümlerin mümkün olduğunu baştan belirler.
- **Türkçe ve küçük model:** TR-MMLU (6.200 soru, 62 bölüm, 39 model) iki şey gösteriyor: tokenleştirme başarıyı belirliyor (H2'deki "Türkçe 1,5–2 kat token" bulgusuyla aynı kök) ve aynı modelde istem değişikliği doğruluğu belirgin biçimde oynatıyor (gemma2:9b dört istemde %55–63). Model küçüldükçe isteme duyarlılık artar.

**Zorunlu:** Lab teslimi; V5.1 ile makinenize sığacak en büyük modeli **tahmin edip** sonra indirip **ölçmek**; yarım sayfa "Hangi iş yerelde, hangi iş bulutta?" notu.

**Hafta 6'ya hazırlık (Mac kullananlar):** Apple Silicon'da Hafta 6 lab'ının ilk adımı için `ollama pull qwen3.5:2b-q8_0` (2,7 GB) komutunu dersten önce çalıştırın.

**Kurulum Hafta 4'ün ödeviydi:** [ollama.com/download](https://ollama.com/download), ardından `ollama pull qwen3.5:2b` (1,9 GB). Makineniz zorlanıyorsa `qwen3.5:0.8b`.

Lab bu hafta **Colab'da değil, kendi bilgisayarınızda** çalışır (dersin tek istisnası; modeli sizin makineniz çalıştıracak): [hafta-05/lab.ipynb](hafta-05/lab.ipynb) ([indir](https://istem-muhendisligi-dersi.vercel.app/lab/5)). Kuramayanlar için iki yedek yol not defterinde yazılı: Ollama cloud anahtarı ya da Colab'a Ollama kurmak — ölçümü herkes yapar.

Lab H3/H4'teki düzeneği taşır: **aynı 6 etiketli yorum, aynı ölçüt**, bu kez yerel modelde; üstüne iki yeni sütun gelir (süre ve token/s). Aynı ölçüm ikinci kez çalıştırılır: iki sonuç arasındaki fark sizin **gürültü tabanınız**dır ve bundan küçük farklara "iyileşme" denmez. Sonra strict JSON şeması yerelde ve Ollama cloud'da denenir (yerelde çalışır, bulutta desteklenmez — H3'teki dersin birebir tekrarı). Son adım karşılaştırma: H4'ün bulut tablosu ile yerel tablo yan yana, ardından iki cümlelik gerekçeli karar. Yerel istek ücretsiz ve sınırsızdır; H4'teki günlük 50 isteğin tersine ölçümü istediğiniz kadar tekrarlarsınız.

`lab.ipynb` ve `sonuclar.md` (tarih, **makine özellikleri**, model ve nicemleme etiketiyle) GitHub reponuzda `hafta-05/` klasörüne konur. Hız sayınız modelin değil, sizin donanımınızın sayısıdır — bu yüzden makine bilgisi zorunlu.

**Bu haftanın sayfası:** [Bilgisayarım hangi modeli kaldırır?](https://istem-muhendisligi-dersi.vercel.app/h05/donanim)

**Ders videoları:** M5.1 Bu dosya nereden geldi? (üretim zinciri; son kare: dosyanın içinde metin yok) · M5.2 Nicemleme (aynı ağırlıklar, daha az bit) · M5.3 Nicemleme nasıl çalışır? (tek bir ağırlık 16 kademeden birine oturuyor; diske numarası yazılıyor) · M5.4 Verinin yolculuğu.

---



### Hafta 6 — Bağlam mühendisliği

**Bu hafta ne öğreneceksiniz?** Beş haftadır tek bir istemi iyileştirdiniz. Bu hafta istemin çevresindeki her şeye bakıyoruz: Pencereye ne girer, ne girmez, neden? Haftanın sorusu: "Bağlam penceresi bir milyon token'a çıktı; her şeyi içine koyalım, bitsin. Neden olmuyor?" Cevabın iki yarısı var: **sığmayan sessizce atılır** ve **sığan da eşit okunmaz**.

- **Bağlam penceresi:** Modelin tek bir cevap üretirken önünde duran metnin tamamı ve üst sınırı. Pencerede olmayan şey model için yoktur. Benzetme: çalışma masası — kütüphanede binlerce kitap olabilir, yalnızca masaya açtıklarınızla çalışırsınız.
- **Pencerede ne var?** Sistem istemi · araç tanımları · sohbet geçmişi · belgeler ve araç sonuçları · son mesaj. Asıl soru çoğu zaman pencerenin en küçük parçasıdır ve hepsi **her turda yeniden gönderilir** (H3'teki `messages` listesi).
- **Bağlam mühendisliği:** İstem mühendisliği ne yazacağınızı sorar; bağlam mühendisliği pencereye neyin gireceğini. Hedef, işi görecek en küçük ve en yüksek sinyalli token kümesidir; her fazladan token modelin **dikkat bütçesinden** düşer (Anthropic, 2025).
- **Künye ile gerçek pencere aynı şey değil:** `ollama show` çıktısındaki `context length` modelin üst sınırıdır; Ollama'nın o istekte açtığı pencere ayrı bir ayardır (`num_ctx`). Varsayılanı için Ollama'nın kendi belgeleri üç ayrı şey söylüyor (4.096 · 2.048 · ekran kartı belleğine göre; kontrol: 19.12.2026) yani makineye göre değişebilir (hocanın makinesinde künyedeki 262.144 token'ın tamamı açıldı; başka makineler ölçülmedi). Tahmin etmeyin: Kendi pencerenizi `ollama ps` çıktısındaki `CONTEXT` sütunundan okuyun; lab'ın ilk adımı ayrıca modelin gerçekten kaç token **okuduğuna** bakar. Apple Silicon'da varsayılan `qwen3.5:2b` MLX ile çalışır ve pencere ayarını yok sayar; bu adım için `ollama pull qwen3.5:2b-q8_0` (2,7 GB) gerekir. Sığmayan kısım hata ya da uyarı vermeden atılır.
- **Ortada kaybolmak (lost in the middle):** Aynı bilgi başta ve sonda iyi, ortada kötü kullanılır. İlk ölçümde (Liu vd., 2023; GPT-3.5-Turbo, 20 belge) cevap belgesi baştayken doğruluk %75,8, ortadayken %53,8 — hiç belge verilmeyen durumun (%56,1) altında. Sayılar 2023 modellerinden; kalıcı olan sayı değil kalıptır ve kendi modelinizde ölçülür.
- **Bağlam çürümesi (context rot):** Girdi uzadıkça, pencere dolmasa bile güvenilirlik düşer (Chroma, 2025: 18 model, 194.480 çağrı). Aranan bilgiye benzeyen tek bir **çeldirici** bile sonucu düşürür.
- **Dört hata biçimi (Breunig, 2025):** zehirlenme (bağlama giren hata tekrar tekrar kaynak gösterilir) · dikkat dağılması (model yeni plan kurmak yerine uzun geçmişi tekrarlar) · karışıklık (gereksiz içerik cevabı bozar; 46 araçla başaramayan model 19 araçla başarıyor) · çatışma (bağlamdaki parçalar çelişir).
- **Dört strateji, dört bedel:** **kademeli açma** (içeriğin kendisi değil adresi taşınır; yanlış belge seçilebilir) · **sıkıştırma** (eski geçmiş özete iner; ayrıntı ve önbellek kaybedilir) · **not alma** (önemli bilgi pencere dışına yazılır; neyi yazacağına model karar verir) · **alt ajan** (keşif ayrı pencerede yapılır, geriye özet döner; toplam token ve süre artar).
- **Sessiz bellek kaybı:** Özet ya da kırpma bir ayrıntıyı düşürdüğünde model "bilmiyorum" demez; akıcı bir cevap uydurur.
- **Alan henüz anlaşmış değil:** Anthropic (2025) uzun görevlerde sıkıştırmayı ilk kaldıraç sayar. Bouchard (2026) kendi ürününde tam geçmişle %92, sıkıştırmayla %38 hatırlama ölçtü ve sıkıştırmanın **önbelleği** bozduğu için tur başına yaklaşık iki kat pahalı olduğunu buldu. Bu ölçüm tek bir üründen, 11–13 turluk sohbetlerden ve az denemeden geliyor; ders kuralı değil, karşı görüştür.
- **Önce kısıtı adlandır:** Sığıyor mu? Pahalı ya da yavaş mı? Kalite **ölçülerek** mi düşüyor? Birine "evet" diyorsanız en hafif çareden başlayın (kırpma, not), sonra yeniden ölçün. Üçüne de "hayır" diyorsanız hiçbir şey yapmayın: Tam geçmiş en basit ve en güvenilir stratejidir.

**Zorunlu:** Lab teslimi; konum tablonuzu grafik olarak `sonuclar.md`'ye eklemek; yarım sayfa "Kendi projemde hangi kısıt geçerli, hangi stratejiyi seçerdim?" notu.

Lab yine **kendi bilgisayarınızda** çalışır (Ollama; ek kütüphane gerekmez): [hafta-06/lab.ipynb](hafta-06/lab.ipynb) ([indir](https://istem-muhendisligi-dersi.vercel.app/lab/6)). Dört adım:

1. **Pencere tuzağı (10 dk):** Uzun bir metnin başına ve sonuna birer kod konur, ikisi de sorulur. Varsayılan pencerede kaç token okundu, hangi kod kayboldu, model bunu söyledi mi?
2. **Konum deneyi (20 dk):** Cevabı iki ayrı cümlede duran bir soru (siparişi kim hazırladı + o kişinin dahili telefonu) ilgisiz cümlelerin arasına gömülür: 3 konum × 4 uzunluk (2 / 8 / 16 / 32 bin token) × 5 deneme. Kelimesi kelimesine eşleşen kolay soruda ders modeli konuma bakmadan hep doğru cevap verdiği için soru bilerek zor seçildi; isteğe bağlı adım ikisini karşılaştırır. Yavaş makineler için küçültülmüş ızgara not defterinde hazır.
3. **Geçmiş stratejileri (20 dk):** 15 turluk bir sohbette ilk turda söylenen müşteri numarası son turda sorulur. Dört kol: tam geçmiş · son 6 mesaj · uzun çıktıları kırpma · özetleme. Ölçülen: hatırlama, okunan token, süre.
4. **Karar (10 dk):** Kendi ölçümünüzde hangi kısıt gerçekten vardı? Kararınızı sayılarınızla yazın.

`lab.ipynb` ve `sonuclar.md` GitHub reponuzda `hafta-06/` klasörüne konur. Son tarih Hafta 8 dersidir (Hafta 7 vize).

**Bu haftanın sayfaları:** [Bağlam bütçesi simülatörü](https://istem-muhendisligi-dersi.vercel.app/h06/butce) · [Ortada kaybolmak: yayımlanmış eğri ve sizinki](https://istem-muhendisligi-dersi.vercel.app/h06/ortada)

**Ders videoları:** M6.1 Bağlam bir bütçedir · M6.2 Ortada kaybolmak · M6.3 Sıkıştırma · M6.4 Kademeli açma · M6.5 Alt ajan izolasyonu.

**Kaynaklar:** [Anthropic, Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents) · [Chroma, Context Rot](https://trychroma.com/research/context-rot) · [Liu vd., Lost in the Middle](https://arxiv.org/abs/2307.03172) · [Breunig, How Long Contexts Fail](https://www.dbreunig.com/2025/06/22/how-contexts-fail-and-how-to-fix-them.html) · [Bouchard, Why We Stopped Compacting Our Agent's Context](https://pub.towardsai.net/we-stopped-compacting-our-agents-context-f1f6282a5715)

---



### Hafta 7 — Ara sınav (vize)

İlk altı haftada ele aldığımız konuları bu sınavla değerlendireceğiz: kavramlar, istem tasarımı, yapılandırılmış çıktı, yerel model kullanımı, bağlam anatomisi ve bağlam stratejileri.

**Format:** Kısa cevap, istem yazma ve kısa kod okuma soruları · 60 dakika.

Sınavdan sonra dersin odağı değişecektir: ilk yarıda edindiğiniz kavramsal temeli, ikinci yarıda uygulamaya dönüştüreceğiz. Belgelerden cevap üretme (RAG), ajan geliştirme ve otomatik döngü tasarımı gibi konular, öğrendiklerinizi gerçek dünya problemlerine taşımanızı sağlayacaktır.

---



### Hafta 8 — RAG: Belgelerinizden cevap üretmek

**Bu hafta ne öğreneceksiniz?** Modele hiç görmediği belgelerden, kaynağını göstererek cevap verdirmeyi. Haftanın sorusu: "Modeliniz SDÜ'nün yönetmeliğini hiç okumadı. Ona yönetmelikten bir soru sorarsanız ne olur?" Belge verilmeyince model akıcı bir cevap **uydurabilir**; doğru parça verilince çoğu kez okur. Ne kadar iyi okuduğu modele bağlıdır.

- **RAG (erişimle desteklenmiş üretim):** Soruyla ilgili parçaları belgelerden arayıp bulmak ve modele soruyla birlikte vermek. Benzetme: kitap açık sınav — kitabı ezberlemezsiniz, doğru sayfayı bulursunuz.
- **Altı adım:** bir kez, önceden: **parçala → göm → sakla**; her soruda: **ara → isteme koy → cevapla**. Cevabı yazan dil modeli yalnızca son adımda çalışır.
- **Hafta 6 bağı:** RAG, kademeli açmanın aramayla yapılanıdır. Bulunan parçalar da bağlamdır; alakasız parça gürültüdür.
- **Arama gömmesi (embedding):** Bir metnin tamamını tek bir vektöre çevirmek; yakın yön, yakın anlam (kosinüs benzerliği). Hafta 2'deki token gömmesinden farklıdır: orada tek bir token'ın, burada bütün bir metnin vektörü vardır. Soru ve belge **aynı** modelle gömülür.
- **Anlam araması kusursuz değil:** Eş sesli kelimeler ve madde numaraları yanıltır. Uzun metin sessizce kırpılabilir; bazı modeller metnin başında görev etiketi ister. Çoğunda hata mesajı çıkmaz.
- **Parçalama (chunking):** Arama belgeyi değil, **parçayı** bulur.

| Yol | Ne yapar? | Bedeli |
| --- | --- | --- |
| **Sabit boyut** | Her N karakterde ya da token'da keser | Cümleyi ortadan bölebilir |
| **Örtüşme** | Komşu dilimler %10–20 üst üste biner | Aynı metin iki kez saklanır |
| **Yapıya duyarlı** | Başlık, madde, paragraf sınırından böler | Belgeye göre kural yazmak gerekir |
| **Anlamsal** (kavramsal) | Konu değişince böler | Yavaş; kazancı tutarlı değil (Qu vd., 2024) |
| **Üstveri (metadata)** | Parçanın yanına belge ve madde yazar | Kaynak göstermek için şart |

- **Bölme ölçülerek seçilir:** Üç SDÜ yönetmeliğinde 100 soruyla (hocanın ölçümü, `bge-m3`, 22.12.2026) doğru parça ilk üçte: 800 karakter 73 · 2.400 karakter 76 · madde madde (en çok 800 karakter, lab ayarı) 89. Büyük parçaların başarısı büyük ölçüde modele daha çok metin vermesinden geliyor: eşit metin verilince 50'ye düşüyor, madde madde bölme 89'da kalıyor.
- **Sihirli boyut yok, sınır var:** 100 soruda tam doğru cevap (hocanın ölçümü, `qwen3.5:9b`, ilk 3 parça, 22.12.2026): sabit 800 karakter 68 · sabit 2.400 karakter 73 · madde madde (en çok 1.500) 74 · madde madde (en çok 800) **81**. Aynı boyutta belirleyici olan, nereden kestiğiniz. Küçük modelde (`qwen3.5:2b`) 1.500'den 800'e geçmek cevapları değiştirmedi (48 → 49).
- **Örtüşme bir sigortadır:** %20 örtüşme kesilen cevapları sıfırladı, ama cevap doğruluğunda net bir artış görülmedi (68 → 72, 73 → 74; %15 örtüşme). Madde madde bölmede gerek yok.
- **Çok parça, az kazanç:** 3 / 5 / 10 parça → 81 / 81 / 84 doğru, süre 2,6 / 3,3 / 5,9 sn.
- **Kaynak göstermek cevabı doğru yapmaz:** Kuralı iki parçaya bölen bir ayarda küçük model "3,00 ve üzeri … en fazla 40 AKTS" yazıp doğru maddeyi kaynak gösterdi; doğrusu 50. Daha büyük model aynı iki parçayı birleştirip 50 dedi. Kaynağın değeri, açıp okuyabilmenizdir.
- **RAG işe yarıyor, ama iki halkası var:** 100 soruda tam doğru cevap (hocanın ölçümü, `qwen3.5:2b` / `qwen3.5:9b`, 22.12.2026): belgesiz 16 / 23 · RAG madde madde (en çok 800) 49 / 81 · doğru fıkra elden verilince 75 / 83. Küçük modelde hataların çoğu okumadan, büyük modelde ise çoğu aramanın parçayı bulamamasından geliyor (19 hatanın 11'i; Hafta 9).
- **İstem:** yalnızca parçalara dayan · parça numarası göster · yoksa "Belgede bulamadım" yaz. Talimat parçalardan **sonra** yinelenir (Hafta 6: konum etkisi).
- **Vektör veritabanı:** Lab'da **Chroma**; Qdrant ve pgvector isim olarak tanıtılır.

**Ne zaman ne?**

| İhtiyaç | Genelde doğru araç |
| --- | --- |
| Davranış, biçim, rol tanımlamak | İstem ve yapılandırılmış çıktı (Hafta 3) |
| Tek ve kısa bir belgeden cevap | Belgeyi doğrudan bağlama koymak |
| Çok sayıda, değişen, kuruma özel belge | RAG |
| Üslubu ya da alan dilini kalıcı değiştirmek | İnce ayar — **bu derste lab yoktur** |
| Araç kullanan, çok adımlı iş | Ajan (Hafta 10 ve sonrası) |

**Zorunlu:** Lab teslimi; kendi seçtiğiniz bir belgeyle (kişisel ya da gizli olmayan) aynı hattı kurup cevabını bildiğiniz 5 soruyla ölçmek; yarım sayfa final projesi konu taslağı.

Lab **kendi bilgisayarınızda** çalışır ve `hafta-08/` klasörünün **tamamını** ister (belgeler ve soru seti içinde): [hafta-08/](hafta-08/) · [depoyu ZIP olarak indir](https://istem-muhendisligi-dersi.vercel.app/lab/8-zip). Dersten önce `ollama pull bge-m3` (1,2 GB) ve sanal ortamda `pip install jupyter chromadb`; komutlar [lab.ipynb](hafta-08/lab.ipynb)'nin başında. Chroma kurulamazsa defter aynı aramayı saf Python'la yapar. Beş adım:

1. **Kurulum (8 dk):** Gömme modeli ve belgeler hazır mı?
2. **Benzerlik (7 dk):** Önce tahmin, sonra ölçüm; modeli yanıltan bir üçlü bulun.
3. **Hattı kur (15 dk):** Parçala, göm, sakla, ara, kaynağıyla cevapla. Cevabı belgede olmayan bir soru da var.
4. **Ölç (20 dk):** 5 bölme biçimi × 100 soru (yalnızca arama), sonra en iyi ve en kötü bölmeyle 12 cevap. Otomatik ✓ işaretine güvenmeyin, okuyun.
5. **Karar (10 dk):** Hangi bölme, hangi sütuna dayanarak?

`lab.ipynb` ve `sonuclar.md` GitHub reponuzda `hafta-08/` klasörüne konur. Son tarih Hafta 9 dersidir. Yönetmelik metinleri ders malzemesidir, resmî metin değildir ([BELGELER.md](hafta-08/belgeler/BELGELER.md)).

**Not:** Final proje konuları bu haftadan sonra netleşecektir.

**Bu haftanın sayfaları:** [Parçalama laboratuvarı](https://istem-muhendisligi-dersi.vercel.app/h08/parcala) · [Anlam haritası](https://istem-muhendisligi-dersi.vercel.app/h08/anlam) · [Mini RAG](https://istem-muhendisligi-dersi.vercel.app/h08/rag)

**Ders videoları:** M8.1 RAG hattı · M8.2 Aynı madde, üç bölme · M8.3 Kelime değil, anlam.

**Kaynaklar:** [Lewis vd., Retrieval-Augmented Generation](https://arxiv.org/abs/2005.11401) · [Chroma, Evaluating Chunking Strategies for Retrieval](https://www.trychroma.com/research/evaluating-chunking) · [Qu vd., Is Semantic Chunking Worth the Computational Cost?](https://arxiv.org/abs/2410.13070) · [Ollama, Embeddings](https://docs.ollama.com/capabilities/embeddings) · [SDÜ Mevzuat ve Karar Sistemi](https://mys.sdu.edu.tr/Mevzuatlar/yonetmelikler)

---



### Hafta 9 — Modern RAG iyileştirmeleri

**Bu hafta ne öğreneceksiniz?** 2025–2026 döneminde pratikte sıklıkla işe yarayan katmanları tanıyacaksınız: **hibrit arama**, **yeniden sıralama (rerank)**, **sorgusal dönüşüm** ve **bağlamsal / geç parçalama**. Yalnızca vektör tabanlı basit arama, çoğu gerçek dünya senaryosunda yeterli sonuç vermemektedir.

#### Güncel "iyi çalışan" yığın (özet)

```text
Parçala (iyi chunking)
  → Hibrit erişim: yoğun (vektör) + seyrek (BM25 / anahtar kelime)
  → Birleştir (örn. RRF)
  → Rerank (ilk 20–50 → en iyi 3–5)
  → Modele ver + mümkünse kaynak/alıntı
```

İsteğe bağlı üst katmanlar: sorgu yeniden yazma, bağlamsal gömme ve ajanın "aramamalı mıyım?" kararını vermesi.

#### Zorunlu konular (uygulama — **birini** laboratuvarda kodlayın)


| Teknik                               | Kısa tanım                                              | Neden gündemde?                                             |
| ------------------------------------ | ------------------------------------------------------- | ----------------------------------------------------------- |
| **Hibrit arama (hybrid)**            | Vektör ve anahtar kelime (BM25) aramayı birlikte yapmak | Kod, isim ve madde numarası gibi tam eşleşmeleri kaçırmamak |
| **Yeniden sıralama (rerank)**        | Bulunan adayları ikinci bir modelle yeniden sıralamak   | Üstteki 3–5 parçanın kalitesini belirgin biçimde artırır    |
| **Sorgu yeniden yazma / genişletme** | Kullanıcı sorusunu aramaya daha uygun hâle getirmek     | Kısa veya muğlak sorularda hatırlamayı iyileştirir          |
| **HyDE**                             | "İdeal cevap metni" üretip o metinle aramak             | Soru ile belge dili çok farklıysa etkili olabilir           |




#### Kavramsal konular (tanıma düzeyi — kod zorunlu değildir; 20–25 dk)


| Teknik                                      | Ne işe yarar?                                                                                                                              |
| ------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------ |
| **Bağlamsal erişim (contextual retrieval)** | Her parçaya, belgedeki yerini anlatan kısa bir özet ekleyip *sonra* gömmektir (Anthropic yaklaşımı; yüksek kazanç, indeks maliyeti vardır) |
| **Geç parçalama (late chunking)**           | Önce uzun metni gömüp sonra parça sınırlarını ayırmaktır; sınırda anlam kaybını azaltma fikridir                                           |
| **Ajan tabanlı / uyarlanabilir RAG**        | Model "aramamalı mıyım, sorguyu değiştirmeli miyim, yeter mi?" diye karar verir (Hafta 10–11 ile bağlantılı)                               |
| **GraphRAG**                                | "Kim kiminle ilişkili?" tipinde çok atlamalı sorular için tasarlanmıştır                                                                   |
| **Hafıza (memory) ve RAG farkı**            | RAG belgelere dayanır; hafıza ise kullanıcı ve oturum tercihlerini tutar (Mem0, Letta)                                                     |
| **ACE**                                     | Bağlamı zamanla iyileşen bir "oyun kitabı" gibi tutma yaklaşımıdır                                                                         |


**RAG değerlendirmesi — RAGAS metrikleri (kavramsal + kısa lab):**

RAG çıktılarını sistematik biçimde değerlendirmek için sektörde **RAGAS** çerçevesi yaygın olarak kullanılmaktadır. Temel üç metrik şunlardır:

- **Sadakat (faithfulness):** Cevap gerçekten verilen belgeden mi üretildi?
- **Cevap alaka düzeyi (answer relevance):** Cevap soruyla ne kadar ilgili?
- **Bağlam hassasiyeti (context precision):** Modele verilen parçalar gerçekten doğru parçalar mı?

5 soruluk sabit bir golden set hazırlayın ve bu metrikleri iyileştirme öncesi/sonrası karşılaştırarak basit bir gerileme testi yapın.

**Zorunlu ödev:** Naive RAG (Hafta 8) ile seçtiğiniz **bir** modern tekniği (hibrit, rerank, sorgu yazma veya HyDE) aynı 5 soruda karşılaştırın; yarım ile bir sayfa arasında sonuç raporu ve kaynak gösterme.

**İleri okuma:** Anthropic Contextual Retrieval, Late Chunking (arXiv), hibrit arama ile RRF özetleri ve RAGAS dokümantasyonu.

---



### Hafta 10 — Ajanlar: Araç kullanan yapay zekâ

**Bu hafta ne öğreneceksiniz?** Modelin yalnızca yazı yazması değil; hesap makinesi, arama motoru veya sizin yazdığınız bir fonksiyon gibi araçları çağırabilmesini sağlayacaksınız. Araç tanımlarının da *bağlamın bir parçası* olduğunu bizzat gözlemleyeceksiniz.

- Ajan, temel olarak LLM, araçlar ve adımlardan oluşan bir yapıdır.
- ReAct yaklaşımı: düşün → araç kullan → sonucu oku → devam et.
- Function calling laboratuvarı: OpenRouter üzerinden araç çağırma destekli bir model ile çalışılacaktır.
- Araç açıklamalarının kısa ve net tutulması gerekir; kötü yazılmış bir araç açıklaması bağlam gürültüsü yaratır.
- **MCP (Model Bağlam Protokolü):** Araçları modele standart biçimde bağlayan protokol — **demo ve kavramsal** düzeyde tanıtılacaktır (sıfırdan sunucu yazılmayacaktır).
- **A2A (Agent-to-Agent Protocol):** Farklı ajanların birbirleriyle standart biçimde iletişim kurmasını sağlayan protokol — isim olarak tanıtılacaktır. MCP araçlara, A2A ajanlara bağlanır; bu iki standart birlikte "bağlantı protokolleri" ailesini oluşturur.
- **Skill:** Belirli bir iş için `SKILL.md` talimat dosyası yazmak.
- LangChain ve CrewAI: var olduklarını bilmeniz yeterlidir; bu derste zorunlu bir framework değildir.
- **Hafta 11'e köprü:** Bir ajanı sınırsız çalıştırmak tehlikeli olabilir; bu nedenle döngü ve harness kavramlarına ihtiyaç duyarız.



#### Ajan belleği (memory) — kavramsal

Ajanlar, tek bir oturum içindeki bağlam penceresinin ötesinde bilgi tutmaya ihtiyaç duyabilir. Bu ihtiyaç, "ajan belleği" kavramını doğurmuştur:

- **Kısa süreli bellek:** Mevcut bağlam penceresi ve oturum geçmişidir.
- **Uzun süreli bellek:** Oturumlar arası kalıcı bilgi; kullanıcı tercihleri, öğrenilen kurallar ve geçmiş kararlar bu katmanda tutulur.
- Mem0, Zep ve Letta gibi araçlar bu alanda öne çıkan çözümlerdir (isim olarak tanıtılacaktır).
- RAG belgelerden bilgi çeker; bellek ise kullanıcı ve oturum bilgisini tutar — ikisi farklı katmanlardır.

**Zorunlu:** 2–3 araçlı küçük bir ajan geliştirmek ve bir `SKILL.md` dosyası yazmak.

---



### Hafta 11 — Döngü ve harness: "Ne zaman bitti? Hangi kurallarla?"

**Bu hafta ne öğreneceksiniz?** Her adımı elle yazmak yerine; hedef, adım limiti, doğrulayıcı ve **mini koşum ortamı (harness)** — izinler ve log — ile otomatik bir çevrim kurmayı öğreneceksiniz.

#### Döngü (loop)

```text
hedef ver → ajan bir adım atsın → doğrulayıcı geçti mi?
  hayır ve adım < N ise tekrar et
  evet ise DUR (başarı)
  adım = N olduysa DUR (limit; başarısız da olsa)
```

- Durma koşulları: test geçti, şema uydu, **insan onayı (HITL)** veya adım limiti doldu.
- Sonsuz döngü ve token faturası riski (OWASP LLM10 ile bağlantılı).
- **Kavramsal:** Andrew Ng'nin üç hız kavramı — (1) ajanın hızlı döngüsü, (2) sizin yönlendirmeniz, (3) dış dünya veya kullanıcı geri bildirimi.
- **Hata ve yeniden deneme:** Araç veya API hata verdiğinde panik yapmamak; 1–2 kez denemek, başarısız olursa durmak veya kullanıcıya sormak.
- **Yedek plan (fallback):** Birincil model veya araç kullanılamadığında yedek modele geçmek ya da "cevaplayamıyorum" mesajı döndürmek.



#### Mini koşum ortamı (harness)

Harness, döngüyü saran bir kabuk olarak düşünülebilir. Üretim ortamında (production) kullanılan Claude Code veya Codex düzeyinde bir sistem kurmamız beklenmiyor; ancak aşağıdaki **kontrol listesini** kodlamanız gerekiyor:


| Bileşen                       | Öğrenci uygulaması                                                                                        |
| ----------------------------- | --------------------------------------------------------------------------------------------------------- |
| Araç izin listesi (allowlist) | Yalnızca izinli 2–3 fonksiyonun çağrılabilmesi                                                            |
| Adım limiti (`max_steps`)     | Örneğin 5 adım                                                                                            |
| Doğrulayıcı                   | En az 5 assert veya test case                                                                             |
| **Gözlem log'u**              | Her adımda: model adı, çağrılan araç, özet sonuç, **token sayısı**, **süre (ms)** ve yaklaşık **maliyet** |
| Hata davranışı                | Araç hata verirse kaydedip yeniden denemek veya durmak                                                    |
| HITL (isteğe bağlı)           | Silme veya gönderim gibi riskli işlemlerde insan onayı istemek                                            |


**Kavramsal (kod yazılmayacak):** Sandbox, worktree, hook'lar ve çok ajanlı orkestrasyon gibi ileri kavramlar tanıtılacaktır; bu derste uygulanmayacaktır.

**Zorunlu lab ve ödev:**
Araç izin listesi (allowlist), `max_steps`, doğrulayıcı (verifier) ve **token, süre ile maliyet alanlarını** içeren adım log'una sahip bir mini ajan döngüsü geliştirmek. README dosyanızda 5–7 maddelik "harness kontrol listesi" yazarak her kuralın neden gerekli olduğunu açıklayın.

---



### Hafta 12 — Güvenlik, etik ve "iyi çalışıyor mu?" kontrolü

**Bu hafta ne öğreneceksiniz?** Başlıca güvenlik risklerini — özellikle istem enjeksiyonu, aşırı yetkili ajan ve sınırsız tüketim — ele alacak, etik sorumlulukları tartışacak ve küçük bir değerlendirme seti oluşturacaksınız. Bu hafta, Hafta 11'deki harness kavramını güvenlikle birleştirir: araç izin listesi, aşırı yetki riskine (Excessive Agency) karşı pratik bir savunma aracıdır.

**OWASP LLM Top 10 (2025) — özet liste:**


| Kod   | Risk (anlaşılır dil)                                              |
| ----- | ----------------------------------------------------------------- |
| LLM01 | İstem enjeksiyonu — kullanıcı metni sistem kurallarını ezer       |
| LLM02 | Hassas bilgi sızdırma                                             |
| LLM03 | Tedarik zinciri riski (kütüphane veya model kaynağı)              |
| LLM04 | Veri veya model zehirleme                                         |
| LLM05 | Model çıktısını güvenmeden çalıştırmak (kod veya komut)           |
| LLM06 | Aşırı yetki — ajanın gereğinden fazla araç veya izne sahip olması |
| LLM07 | Sistem isteminin sızması                                          |
| LLM08 | Vektör ve embedding zayıflıkları (RAG tarafı)                     |
| LLM09 | Yanlış bilgi üretme (hallucination)                               |
| LLM10 | Sınırsız tüketim — kontrolsüz maliyet veya istek                  |


**Lab odağı:** LLM01, LLM06 ve LLM10.

**Korkuluklar (guardrails) — kavramsal ve kısa uygulama:**

- **Girdi tarafı:** Enjeksiyon kalıpları ve aşırı uzun girdi tespiti.
- **Çıktı tarafı:** Şema doğrulama (önceki haftalarda ele alındı); PII (ad, telefon, TC kimlik no) sızdırma farkındalığı — basit bir regex veya maskeleme denemesi yeterlidir.
- Model cevabını doğrudan `exec` veya shell'e aktarmamak (LLM05).



#### Etik ve sorumlu yapay zekâ (kavramsal tartışma, ~15 dk)

Güvenlik risklerinin yanı sıra, yapay zekâ uygulamalarının etik boyutunu da değerlendirmek bir mühendislik sorumluluğudur:

- **Önyargı (bias):** Model çıktısındaki cinsiyet, dil ve kültür kaynaklı önyargı örnekleri incelenecektir.
- **Şeffaflık:** Kullanıcıya "bu cevap bir yapay zekâ tarafından üretilmiştir" bildirimi yapılması gerekliliği tartışılacaktır.
- **Sorumluluk:** Model uydurma (hallucination) üretebilir; son kararı her zaman insan vermelidir.
- **Düzenleme farkındalığı:** AB AI Act ve Türkiye'deki gelişmeler isim düzeyinde tanıtılacaktır.

**Değerlendirme disiplini:**

- Sabit **golden set** (5–20 örnek) ve şema/assert ile doğrulama.
- LLM-as-judge yaklaşımına kısa bir bakış.
- **RAGAS metrikleri** (Hafta 9'da tanıtılan) proje değerlendirmesinde kullanılabilir.
- Geleneksel metrikler (BLEU, ROUGE) üretken yapay zekâ değerlendirmesinde artık yetersiz kabul edilmektedir; referans olarak bilinmesi yeterlidir.

**Zorunlu:** Enjeksiyon örneği denemek; proje için 5'lik doğrulayıcı ve golden set taslağı hazırlamak (araç izin listesi notu dahil); kısa PII farkındalık notu yazmak.

---



### Hafta 13–14 — Proje sunumları ve kapanış

Son iki hafta proje sunumlarına ayrılmıştır. Her gruba 15–20 dakika süre verilecektir; canlı demo zorunludur.

Dönemin genel bir özeti yapılacaktır: bağlam yönetimi, döngü ve mini koşum ortamı bir bütün olarak ele alınacak, bu becerilerin kariyer yollarındaki karşılıkları tartışılacaktır. Sektörde unvanlar hızla değişiyor (Context Engineer, Agent Engineer, Harness Engineer gibi); ancak temel beceri değişmiyor: **istem, bağlam ve doğrulayıcılı döngü**.

---



## Proje teslim listesi

Final projenizde aşağıdaki bileşenlerin eksiksiz teslim edilmesi beklenmektedir:

1. **GitHub deposu:** Çalışan kod ve kurulumu anlatan README dosyası.
2. **Dokümantasyon:** Mimari kararlar, kurulum adımları, istem-bağlam notları ve doğrulayıcı açıklaması.
3. **Demo videosu:** 3–5 dakikalık kısa bir tanıtım videosu.
4. **Sunum:** PDF formatında sunum dosyası.
5. **Rapor:** 5–10 sayfa arasında yazılı rapor.
6. **Etik değerlendirme notu:** ½ sayfalık kısa bir değerlendirme (uydurma riski, önyargı riski ve kullanıcıya bildirim).



### Konu örnekleri

Aşağıdaki örnekler size fikir vermesi içindir; farklı bir konu da önerebilirsiniz:

- Ders notlarından soru-cevap sistemi (RAG) ve 5 test senaryosu.
- Araç kullanan araştırma asistanı: adım sınırı ve araç izin listesi ile.
- Quiz üreten bot: JSON şema testleri ile doğrulama.
- E-posta sınıflandırma: yapılandırılmış çıktı kullanarak.
- Belge özetleme: compaction denemesi ile.
- Mini koşum ortamlı ajan: log, max_steps ve doğrulayıcı ile.

---



## Araçlar



### Derste fiilen kullanacağımız araçlar

Aşağıdaki araç ve kütüphaneler, hem endüstri pratiğine uygunluk hem de öğrenme kolaylığı gözetilerek seçilmiştir:

- Python, Pydantic ve JSON Schema
- **OpenRouter** (birincil bulut API — tek anahtar, birden fazla model)
- `openai` Python SDK (OpenRouter ile `base_url` değiştirilerek kullanılır)
- **Ollama** (birincil yerel araç; CLI ve API)
- **LM Studio** (alternatif yerel GUI)
- Chroma (vektör veritabanı)



### İsim olarak tanıyacağımız araçlar

MCP, A2A, Agent Skills, LangChain, CrewAI, DSPy, RAGAS, Mem0; OpenAI ve Anthropic SDK'ları (doğrudan hesap açmak zorunlu değildir).

---



## Kaynaklar



### Kısa ve öncelikli

1. [Anthropic — Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
2. [OWASP LLM Top 10 2025](https://owasp.org/www-project-top-10-for-large-language-model-applications/)
3. [OpenRouter Docs](https://openrouter.ai/docs) — OpenAI uyumlu API kullanımı
4. [Anthropic — Contextual Retrieval](https://www.anthropic.com/news/contextual-retrieval)
5. [RAGAS Documentation](https://docs.ragas.io/) — RAG değerlendirme metrikleri
6. [ReAct: Reasoning and Acting](https://arxiv.org/abs/2210.03629) (Yao et al., 2023) — **özet** okumak yeterlidir
7. [Retrieval-Augmented Generation](https://arxiv.org/abs/2005.11401) (Lewis et al., 2020) — **özet** okumak yeterlidir



### İleri kaynaklar (zorunlu değildir)

1. [Context Engineering survey](https://arxiv.org/abs/2507.13334)
2. [ACE](https://arxiv.org/abs/2510.04618)
3. [Hugging Face Context Course](https://huggingface.co/learn/context-course/unit0/introduction)
4. [Model Context Protocol](https://modelcontextprotocol.io)
5. [Google A2A Protocol](https://google.github.io/A2A/)
6. [DSPy — Programming, not Prompting](https://dspy.ai)
7. [LangChain — The Anatomy of an Agent Harness](https://www.langchain.com/blog/the-anatomy-of-an-agent-harness) (kavramsal okuma)



### Öğretici siteler

- [Learn Prompting](https://learnprompting.org)
- [Prompting Guide](https://www.promptingguide.ai)
- [DeepLearning.AI — ChatGPT Prompt Engineering for Developers](https://www.deeplearning.ai/short-courses/chatgpt-prompt-engineering-for-developers/)
- [DeepLearning.AI — AI Agentic Design Patterns](https://www.deeplearning.ai/courses/)
- [Hugging Face — The Context Course](https://huggingface.co/learn/context-course/unit0/introduction)
- [OpenRouter Docs](https://openrouter.ai/docs)
- [Ollama Docs](https://docs.ollama.com)
- [LM Studio](https://lmstudio.ai)

---



## Dönem sonu çıktıları (kontrol listesi)

Bu listeyi dönem sonunda kendinize sorun; her maddeye güvenle "evet" diyebiliyorsanız dersin hedeflerine ulaşmışsınız demektir.

- [ ] LLM'nin ne olduğunu; token, BPE ve token embedding kavramları arasındaki farkı açıklayabiliyorum.
- [ ] Etkili istem tasarlayabiliyorum ve JSON çıktı formatı oluşturabiliyorum; istemi dosyada sürümleyebiliyorum.
- [ ] OpenRouter, Ollama veya LM Studio ile çalışabiliyorum; ucuz ve güçlü model arasında bilinçli seçim yapabiliyorum.
- [ ] Bağlam ve istem arasındaki farkı örneklerle açıklayabiliyorum.
- [ ] Compaction veya JIT yöntemiyle bağlamı sadeleştirebiliyorum.
- [ ] Basit bir RAG sistemi kurabiliyorum; chunk, overlap ve embedding ayarlarını deneyebiliyorum; kaynak gösterebiliyorum.
- [ ] En az bir modern RAG iyileştirmesini (hibrit arama, rerank veya sorgu yazma) açıklayıp deneyebiliyorum.
- [ ] RAGAS metriklerinin ne işe yaradığını açıklayabiliyorum.
- [ ] Araç kullanan bir mini ajan yazabiliyorum.
- [ ] Araç izin listesi, max_steps, doğrulayıcı ve token/süre log'u içeren bir mini döngü ve harness kurabiliyorum.
- [ ] MCP, A2A ve Skill arasındaki farkları söyleyebiliyorum.
- [ ] OWASP listesinden en az 3 riski ve basit guardrail fikrini örneklerle açıklayabiliyorum.
- [ ] Yapay zekâ uygulamalarında temel etik sorumlulukları (önyargı, şeffaflık, sorumluluk) tartışabiliyorum.
- [ ] MVP düzeyinde çalışan bir uygulama teslim edebiliyorum.

---



## Son söz

Bu ders boyunca, yapay zekâ araçlarını kullanmanın ötesine geçerek onlarla sistematik biçimde çalışmanın temellerini atacağız. Alan hızla gelişiyor; bugün kullandığımız araçlar ve modeller yarın değişebilir. Ancak bu derste edindiğiniz sistematik düşünme becerisi — iyi istem yazmak, bağlamı yönetmek, döngü ve kontrol mekanizmaları kurmak — hangi araç gelirse gelsin size sağlam bir temel oluşturacaktır.

Sorularınız ve önerileriniz için: [asimyuksel@sdu.edu.tr](mailto:asimyuksel@sdu.edu.tr)