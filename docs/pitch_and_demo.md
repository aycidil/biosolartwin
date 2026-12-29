# 3 Dakikalık Jüri Sunum Akışı (Pitch), Canlı Demo Senaryosu ve Soru-Cevap Rehberi

Bu rehber, Turkcell Yarının Teknoloji Liderleri yarı final ve final jürisi (Turkcell üst yönetimi, TÜBİTAK, TAZI AI ve HBR Türkiye liderleri) karşısında **180 saniyede maksimum teknik güven ve ticari heyecan** yaratmak üzere kurgulanmıştır.

---

## 1. 3 Dakikalık (180 Saniye) Sunum Akışı

### [0:00 – 0:30] Kanca ve Görünmeyen Mühendislik Kaybı *(Konuşmacı: Ayça İdil Özbek)*
> "Yazın öğle saatinde İstanbul'da bir veri merkezinin veya fabrika çatısının sıcaklığı **70 dereceye** ulaşıyor. O çatıya kurduğunuz güneş panelleri, 25 derecenin üzerindeki her 1 derecede güç kaybediyor ve yaz pikinde **%15'e varan üretim kaybı** yaşıyor. Aynı çatı kışın sağanak yağışta suyu doğrudan şehir şebekesine boşaltıp taşkın yükünü büyütüyor.  
> Çözüm doğada ve mühendislikte kanıtlanmış durumda: **Biyosolar Çatı** — yani güneş panelinin altına yerleştirilen kuraklığa dayanıklı yeşil çatı katmanı. Bitkilerin buharlaşma-terleme etkisi paneli **5 ila 8 derece soğutarak elektrik üretimini artırıyor**, yağmur suyunun **%60'ından fazlasını** tutuyor ve binayı yalıtıyor.  
> Peki neden her çatı biyosolar değil? Çünkü bugüne kadar binlerce bina arasından **hangi çatının 3B gölge, statik yük ve termal ısı adası açısından buna uygun olduğunu** sahaya çıkmadan söyleyen bir karar motoru yoktu. Karşınızda **BioSolarTwin**!"

### [0:30 – 1:10] Nasıl Çalışıyor? 3B Geomatik + Fizik-Bilgili Açıklanabilir AI *(Konuşmacı: Aziz Er / Ömer Coşar)*
> "BioSolarTwin, klasik 2 boyutlu güneş haritalarının kör noktasını üç katmanla çözüyor:  
> Birincisi, **3B fotogrametri ve LiDAR nokta bulutundan** çatının gerçek eğimini, bakısını, baca ve klima ünitesi gölgelerini çıkarıyoruz.  
> İkincisi, **Sentinel-2 ve Landsat termal uydu verileriyle** binanın Kentsel Isı Adası stresini ölçüp fiziksel PV hücre sıcaklığı ve hidrolojik yüzey akış denklemlerini çözüyoruz.  
> Üçüncüsü, **Açıklanabilir Yapay Zekâ ve Güvenlik Kilidi** motorumuz her binanın statik yük kapasitesini denetliyor; binayı *Biyosolar Hibrit, Standart GES, Yeşil Çatı* veya *Uygun Değil* olarak sınıflandırıyor ve sabit yatırım bütçesi altında en yüksek getirili portföyü saniyeler içinde seçiyor."

### [1:10 – 2:15] Canlı Ürün Demosu *(Ekran: BioSolarTwin Offline Web Arayüzü — Konuşmacı: Sude Şuara Karakuş)*
*(Aşağıdaki Bölüm 2'deki 4 adımlı canlı tıklama senaryosu ekranda eşzamanlı gösterilir — 65 saniye.)*

### [2:15 – 3:00] Turkcell Sinerjisi, İş Modeli ve Kapanış *(Konuşmacı: Ayça İdil Özbek)*
> "BioSolarTwin, Turkcell için iki yönlü stratejik değer üretiyor:  
> **Birincisi, Turkcell'in kendi altyapısı:** Soğutma yükü en kritik tesisler olan **Turkcell Veri Merkezleri ve Şebeke Santral Binaları**, ilk pilot müşterimiz olarak aynı çatıdan hem daha fazla temiz elektrik hem de doğal yalıtım kazanabilir.  
> **İkincisi, yeni bir B2B ve Akıllı Şehir geliri:** Belediyelere ve Türkiye'deki 400'den fazla OSB'ye bu platformu **Turkcell Bulut SaaS + çatı nemi ve panel sıcaklığını doğrulayan Turkcell NB-IoT sensör paketi** olarak ölçekliyoruz.  
> Şu an gördüğünüz çalışan prototipimizle, şehirlerimizin çatılarını ısınan beton yüzeylerden akıllı enerji ve su santrallerine dönüştürmeye hazırız. Teşekkür ederiz!"

---

## 2. Canlı Demo Senaryosu (Adım Adım Uygulama Akışı)

> **Hazırlık:** Demo tamamen **çevrimdışı (offline)** çalışır; internet bağlantısı kopsa bile `python -m src.server` (`http://127.0.0.1:8000`) veya doğrudan `web/index.html` üzerinden sıfır gecikmeyle açılır. Tüm verilerin **örnek/sentetik kampüs verisi** olduğu arayüzde şeffafça belirtilmiştir.

1. **Adım 1 — Kampüs Dijital İkiz Görünümü (10 sn):**
   * Arayüz açıldığında 14 sentetik kampüs/sanayi binası 2.5B izometrik çatı haritasında renk kodlu olarak görünür (*Zümrüt Yeşili: Biyosolar Hibrit, Kehribar Sarısı: Standart GES, Turkuaz: Ekstansif Yeşil Çatı, Gri: Uygun Değil*).
   * Üst KPI bandında toplam elektrik üretimi, **biyosolar soğutma sayesinde kazanılan ekstra MWh**, tutulan binlerce $\text{m}^3$ yağmur suyu ve $\text{tCO}_2\text{e}$ azaltımı vurgulanır.
2. **Adım 2 — "Yıldız Aday" Veri Merkezi Çatısı İncelemesi (`SYN-BLD-01`) (25 sn):**
   * Haritada **`SYN-BLD-01` (Örnek Veri Merkezi A - Sentetik)** binasına tıklanır.
   * Sağ panelde: `+6,8 °C` termal ısı adası anomalisi, düşük 3B gölgeleme ve yüksek betonarme statik kapasite (`240 kg/m²`) görünür.
   * *Standart GES vs. Biyosolar Hibrit* karşılaştırma grafiğinde biyosolar sistemin panel sıcaklığını **~7,4 °C düşürerek yıllık elektrik üretimini +%5,8 artırdığı** ve yılda **1.300+ $\text{m}^3$ yağmur suyu** tuttuğu gösterilir.
   * Alt kısımdaki **Açıklanabilir Karar Çubukları (XAI)** jürinin gözü önünde kararın % kaçının güneş, termal stres, taşkın ve ROI'den geldiğini şeffafça açıklar.
3. **Adım 3 — Statik Güvenlik Kilidi Gösterimi (`SYN-BLD-06`) (15 sn):**
   * **`SYN-BLD-06` (Örnek Hafif Çelik Lojistik Depo - Sentetik)** binasına tıklanır.
   * Çatı alanı çok geniş ve güneşli olmasına rağmen statik ek yük kapasitesi yalnızca `55 kg/m²` olduğu için sistemin **Güvenlik Kilidini** devreye sokup yaş toprak yükünü (`110 kg/m²` eşiği) reddettiği ve binayı güvenli biçimde **`Standart Hafif GES`**'e yönlendirdiği gösterilir.
4. **Adım 4 — Canlı Bütçe (CAPEX) Portföy Optimizasyonu (15 sn):**
   * Üstteki **Yatırım Bütçesi Kaydırıcısı (Slider)** `40.000.000 TL`'den `15.000.000 TL`'ye çekilir.
   * Haritadaki seçili binaların ve sağdaki yatırım sepetinin anında güncellendiği, kısıtlı bütçeyle birim TL başına en yüksek enerji + iklim faydasını sağlayan öncelikli binaların otomatik seçildiği gösterilir.

---

## 3. Olası Jüri Soruları ve Stratejik Yanıtlar

### Soru 1 (Mühendislik & Fizik): *"Biyosolar çatının güneş paneli verimini artırdığını söylediniz; ancak yeşil çatının ilk yatırım maliyeti (CAPEX) standart GES'ten çok daha yüksek değil mi? Ekonomik olarak nasıl geri dönüyor?"*
* **Yanıt:** "Çok haklısınız; sadece elektrik satışına bakarsanız yeşil çatı katmanı ilk yatırımı artırır. Ancak BioSolarTwin tam da bu yüzden **her çatıya biyosolar önermiyor**! Algoritmamız biyosolar sistemi yalnızca (1) yaz yüzey sıcaklığı anomalisi çok yüksek olan, (2) çatı altında yüksek klima/soğutma yükü bulunan (veri merkezi, ofis, hastane gibi) ve (3) yağmur suyu drenaj/taşkın maliyeti kritik olan düz betonarme çatılara öneriyor. Elektrik verim artışı (+%5–6) + bina soğutma faturası düşüşü + membran ömrünün UV'den korunarak 2 katına çıkması birleştiğinde toplam yaşam döngüsü NPV'si pozitif ayrışıyor. Soğutma ihtiyacı olmayan hafif çelik bir depoya ise sistemimiz doğrudan düşük CAPEX'li **Standart GES** öneriyor."

### Soru 2 (Yapısal Güvenlik): *"Deprem ülkesiyiz. Çatıya suya doygun toprak ve bitki çıkarmak bina statiği için risk oluşturmaz mı?"*
* **Yanıt:** "Sistemimizin en kritik katmanı **Zorunlu Statik Güvenlik Kilidi (Hard Guardrail)**. Biz derin topraklı (300–400 $\text{kg/m}^2$) bahçe çatı değil, yalnızca 6–8 cm kalınlığında hafif volkanik tüf/perlit substratlı **ekstansif Sedum biyosolar** sistemleri (suya doygun halde ~90–110 $\text{kg/m}^2$) modelliyoruz. Buna rağmen bina yapım yılı veya taşıyıcı tipi 110 $\text{kg/m}^2$ emniyet eşiğinin altındaysa yapay zekâ skoru ne kadar yüksek çıkarsa çıksın sistem yeşil çatıyı kilitliyor. Ayrıca çıktılarımızda yerinde inşaat mühendisi statik tahkikini zorunlu adım olarak işaretliyoruz."

### Soru 3 (Yapay Zekâ & Veri Bilimi): *"Burada neden derin öğrenme (kara kutu model) yerine fizik-bilgili çok kriterli açıklanabilir bir karar motoru kullandınız?"*
* **Yanıt:** "Çünkü belediye veya kurumsal yatırım komitesi milyonlarca liralık altyapı bütçesini onaylarken *'model öyle tahmin etti'* cevabını kabul etmiyor; *'neden A binası B binasının önünde?'* sorusunun hesabını istiyor. Biz görüntüden 3B çatı/engel segmentasyonu aşamasında makine öğrenmesini kullanırken; enerji, sıcaklık ve yatırım karar katmanında **fizik denklemleriyle sınırlandırılmış açıklanabilir skorlama ve kesikli portföy optimizasyonu** kullanıyoruz. Üstelik Faz 3'te çatıya koyacağımız **Turkcell NB-IoT** sıcaklık/nem sensörlerinden akan gerçek zamanlı veriyle fiziksel modelimizin soğutma katsayılarını sahada sürekli kalibre ediyoruz."

### Soru 4 (İklim & Bakım): *"İstanbul'da yazın 2 ay yağmur yağmazsa yeşil çatı kurumaz mı? Kurursa soğutma etkisi kaybolmaz mı?"*
* **Yanıt:** "Ekstansif biyosolar çatılarda çim değil, CAM fotosentezi yapan ve haftalarca susuz yaşayabilen etli yapraklı **Sedum** türleri kullanılıyor. Üstelik biyosolar geometride güneş panellerinin kendisi çatı üzerinde yarı-gölgeli koridorlar oluşturarak toprağın nem kaybını çıplak yeşil çatıya göre yavaşlatıyor. Kış ve bahar aylarında çatının tuttuğu yağmur suyunun küçük bir kısmının sarnıçta depolanıp temmuz-ağustos pik sıcaklığında NB-IoT nem sensörü tetiklemesiyle damla nemlendirme yapmasıyla hem sıfır şebeke suyu harcanıyor hem de maksimum PV soğutma verimi korunuyor."

### Soru 5 (Uzaktan Algılama Çözünürlüğü): *"Landsat termal bandının doğal çözünürlüğü 100 metre civarında; tekil bir binanın çatı sıcaklığını buradan nasıl ayırt ediyorsunuz?"*
* **Yanıt:** "Harika bir geomatik sorusu! Landsat 8/9 TIRS (100 m → 30 m yeniden örneklenmiş) bandını tek başına bina kenarı çizmek için kullanmıyoruz; mahalle/ada ölçeğindeki **Kentsel Isı Adası arka plan anomalisini** ölçmek ve **Sentinel-2'nin 10 metre çözünürlüklü NDVI ve yüzey albedosu** ile keskinleştirmek (thermal downscaling) için kullanıyoruz. Çatı sınırlarını ve 3B engelleri ise yüksek çözünürlüklü fotogrametri/LiDAR yüzey modelinden (DSM) santimetre-desimetre hassasiyetinde alıyoruz."

### Soru 6 (Turkcell Stratejisi): *"Bu ürün Turkcell'in mevcut ürün portföyünde nereye oturuyor?"*
* **Yanıt:** "İki noktaya doğrudan oturuyor: İlk olarak Turkcell Enerji ve Tesis Yönetimi bünyesinde **Turkcell Veri Merkezleri ve Santral Binalarının** kendi güneş + soğutma verimliliği yatırımlarını optimize edecek iç mühendislik aracı olarak. İkinci olarak **Turkcell Dijital İş Servisleri** altında belediyelere ve Yeşil OSB'lere satılan Akıllı Şehir çözümlerine yeni bir dikey ekliyor ve her kurulan biyosolar çatıyı yıllarca **Turkcell NB-IoT** sensör aboneliğine bağlıyor."
