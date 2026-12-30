# Turkcell Yarının Teknoloji Liderleri — Proje Başvuru Teklifi

> **Not:** Bu doküman, yarışmanın resmî `basvuru-dokumani.docx` şablonundaki **8 zorunlu bölüme ve karakter disiplinine** birebir uyumlu olacak şekilde hazırlanmıştır. İçerdiği tüm kampüs/bina simülasyon rakamları **örnek/sentetik demo verisi** üzerinden hesaplanmış olup gerçek kişi veya kurum gizli verisi içermez.

---

## Proje Başvuru Bilgileri

* **Proje Adı:** BioSolarTwin — 3B Mekânsal Dijital İkiz ve Açıklanabilir Yapay Zekâ Destekli Biyosolar Çatı Karar Destek Platformu
* **Proje Teknoloji Teması Tercihleri:**
  * **1. Tercih:** Enerji, İklim ve Yeşil Teknolojiler
  * **2. Tercih:** Akıllı Şehirler, IoT ve Mobilite
  * **3. Tercih:** Yapay Zekâ, Veri Bilimi ve Akıllı Sistemler
* **Proje Odak Uygulama Alanı:** Yenilenebilir Enerji Optimizasyonu, Yeşil Altyapı / Veri Merkezi & Bina Enerji Verimliliği, Kentsel Dijital İkiz
* **Proje Çekirdek Ekibi:** Ayça İdil Özbek, Aziz Er, Ömer Coşar, Sude Şuara Karakuş *(İTÜ Geomatik Mühendisliği — Resmî 3 kişilik başvuru formu uyum planı için bkz. `docs/team_roles.md`)*

---

## 1. Ekip Yapısı ve Yetkinlikler
*(Resmî Şablon Limiti: Azami 1.200 Karakter)*

Ekibimiz İstanbul Teknik Üniversitesi (İTÜ) Geomatik Mühendisliği lisans öğrencilerinden oluşan, 3B mekânsal veri mühendisliği, uzaktan algılama ve yenilenebilir enerji optimizasyonu alanlarında tamamlayıcı uzmanlığa sahip disiplinli bir proje grubudur:

* **Ayça İdil Özbek (Proje Sorumlusu — Enerji/Uzaktan Algılama & Ürün Stratejisi):** Sentinel-2/Landsat uydu görüntü analizi, güneş enerjisi (GES Academy) ve biyosolar çatı fiziği, SHGM İHA-1 pilot lisansı, Python/SQL ve iş geliştirme deneyimine sahiptir (Enerjisa & Womentum 2026 İnovasyon Yarışması kategori 2.'si).
* **Aziz Er (3B Fotogrametri & Nokta Bulutu Mühendisi):** LiDAR/İHA nokta bulutu işleme, DSM/DTM üretimi, 3B çatı düzlemi/eğim/bakı/engel (baca, parapet, HVAC) segmentasyonu ve güneş gölgeleme simülasyonundan sorumludur.
* **Ömer Coşar (Mekânsal Veri Bilimi & AI Modelleme):** PostGIS/GeoPandas veri hattı, çok kriterli karar analizi ve bütçe kısıtlı açıklanabilir optimizasyon motorunu geliştirmektedir.
* **Sude Şuara Karakuş (Görselleştirme, UX & Dokümantasyon):** 2.5B/3B interaktif karar destek arayüzü, kartografik tasarım ve teknik raporlamayı yürütmektedir.

Ekip üyeleri haftalık ortalama 15–20 saat ayırmakta olup İTÜ akademik danışmanlığıyla desteklenmektedir.

---

## 2. Projenin Kısa Özeti
*(Resmî Şablon Limiti: Azami 1.000 Karakter)*

Kentsel ve endüstriyel çatılarda klasik güneş panelleri (GES), yazın 65–75 °C'ye ulaşan çatı yüzey sıcaklığı nedeniyle %10–18 ısıl verim kaybı yaşarken; geçirimsiz çatılar kentsel ısı adası (UHI) ve ani sağanaklarda sel/taşkın riskini büyütmektedir. **Biyosolar çatı** (yeşil çatı bitki örtüsü + PV panel entegrasyonu), bitkisel buharlaşma-terleme (evapotranspirasyon) ile panel sıcaklığını 5–9 °C düşürerek elektrik üretimini artırmakta, yağmur suyunu tutmakta ve bina soğutma yükünü azaltmaktadır.

**BioSolarTwin**; 3B fotogrametri/LiDAR çatı geometrisi, uydu termal yüzey sıcaklığı (LST) ve hidrolojik akış modellerini birleştiren açıklanabilir yapay zekâ destekli bir **mekânsal dijital ikiz platformudur**. Kampüs, belediye, OSB ve veri merkezi binalarının çatılarını sahaya çıkmadan analiz ederek her bina için *Biyosolar Hibrit, Standart GES, Yeşil Çatı* veya *Uygun Değil* kararını üretir; bütçe kısıtı altında maksimum enerji, su ve karbon getirili yatırım portföyünü optimize eder.

---

## 3. Problem, İhtiyaç ve Hedef Kullanıcı
*(Resmî Şablon Limiti: Azami 1.800 Karakter)*

### Tanımlanan Temel Problem
Türkiye'de kurumsal kampüsler, Organize Sanayi Bölgeleri (OSB), veri merkezleri ve belediyeler Net-Sıfır hedefleri doğrultusunda çatı GES yatırımlarını hızlandırmaktadır. Ancak mevcut planlama sürecinde üç kritik mühendislik problemi göz ardı edilmektedir:
1. **Isıl Verim Kaybı (Thermal Derating):** Kristal silisyum PV paneller 25 °C (STC) üzerinde her 1 °C hücre sıcaklığı artışında yaklaşık %0,38–0,45 güç kaybeder. Koyu renkli beton/membran çatılarda yazın oluşan mikro-iklim, yıllık potansiyel üretimin önemli bir bölümünü silmektedir.
2. **İklim ve Taşkın Kırılganlığı:** Yoğun kentlerde çatı yüzeyleri ısı adası etkisini şiddetlendirerek bina klima tüketimini artırmakta; %85–90 yüzey akış katsayısına sahip geçirimsiz çatılar kentsel altyapıda taşkın piklerini büyütmektedir.
3. **2B Körlük ve Yanlış Çatı Seçimi:** Mevcut güneş haritaları çatıları düz 2B poligon saymakta; parapet/klima ünitesi gölgelerini, statik yük sınırlarını ($\text{kg/m}^2$) ve yeşil çatı-PV sinerjisini birlikte hesaplayamamaktadır.

### Hedef Kullanıcı vs. Müşteri Ayrımı
* **Kullanıcılar:** Enerji ve tesis yöneticileri, belediye iklim/CBS birimleri, GES EPC mühendislik ekipleri, sürdürülebilirlik uzmanları.
* **Ödeme Yapan Müşteriler (B2B / B2G):** Büyük kurumsal tesis ve veri merkezi işletmecileri (başta Turkcell), OSB yönetimleri, büyükşehir/ilçe belediyeleri, üniversite kampüsleri ve ticari gayrimenkul fonları.

### Mevcut Alternatiflerin Yetersizliği
PVGIS veya Google Solar gibi araçlar yalnızca 2B/kaba ışınım tahmini sunar; biyosolar evapotranspirasyon soğutma kazancını, yağmur suyu tutumunu, kentsel ısı adası önceliğini ve bütçe kısıtlı çoklu bina portföy optimizasyonunu tek sepette çözemez.

---

## 4. Çözüm, Sağladığı Değer ve Özgünlük
*(Resmî Şablon Limiti: Azami 2.200 Karakter)*

**BioSolarTwin**, çok katmanlı uzaktan algılama ve 3B geomatik verisini fizik-bilgili (physics-informed) açıklanabilir karar motoruyla birleştiren uçtan uca bir web karar destek sistemidir. Kullanıcı bir kampüs veya ilçe sınırını seçtiğinde sistem her binanın çatısını dijital ikiz olarak modeller, bütçe hedefini girer ve saniyeler içinde bina bazlı yatırım reçetesini alır.

### En Önemli 3 Özgün Özellik
1. **Fizik-Bilgili Biyosolar Sinerji Motoru (PV + Evapotranspirasyon + Hidroloji):** Standart çatı ile sedum tabanlı biyosolar çatı arasındaki hücre sıcaklığı farkını ($\Delta T_{\text{bio}}$), buna bağlı ekstra elektrik üretim kazancını ($+\Delta \text{MWh/yıl}$), tutulan yağmur suyu hacmini ($\text{m}^3/\text{yıl}$) ve bina HVAC yalıtım tasarrufunu eşzamanlı hesaplar.
2. **3B Engel, Gölge ve Statik Yük Güvenlik Filtresi:** Nokta bulutu/DSM türevli eğim, bakı, net kullanılabilir alan (baca/HVAC/parapet düşülmüş) ve saatlik 3B gölgeleme katsayısını; bina yaşı/taşıyıcı tipine bağlı yaş toprak+panel statik yük eşiği ($\ge 110\text{ kg/m}^2$ biyosolar, $\ge 25\text{ kg/m}^2$ hafif GES) ile birlikte denetler.
3. **Açıklanabilir Yapay Zekâ (XAI) ve Portföy Optimizasyonu:** Her çatı için neden *Biyosolar Hibrit* veya *Standart GES* önerildiğini faktör ağırlıklarıyla (% güneş kazancı, % termal ısı adası aciliyeti, % taşkın azaltımı, % finansal ROI) şeffafça açıklar ve sabit yatırım bütçesi (CAPEX) altında en yüksek çok-amaçlı faydayı sağlayan binaları otomatik seçer.

### Taklit Edilebilirlik Engeli ve Patent / Fikrî Mülkiyet Potansiyeli
Uydu termal anomalisi (LST) ile 3B fotogrametrik gölgeleme matrisini birleştirip mikro-iklim soğutmalı PV verim denklemini çözen **mekânsal füzyon algoritması** ve sahada **Turkcell NB-IoT** çatı sıcaklık/nem sensörlerinden gelen canlı telemetri ile kendi katsayılarını kalibre eden kapalı-çevrim dijital ikiz mimarisi özgün yazılım/yöntem patenti potansiyeli taşımaktadır.

---

## 5. Ürün Yapısı, Teknik Altyapı ve Uygulanabilirlik
*(Resmî Şablon Limiti: Azami 3.000 Karakter)*

### Girdi – İşlem – Çıktı Mimarisi
1. **Girdi Katmanı:**
   * *3B Geometri:* İHA fotogrametrisi / LiDAR nokta bulutu türevli DSM–DTM, bina ayak izleri (GeoJSON/PostGIS), çatı eğimi, bakı (azimut), engel oranı ve 3B gölgeleme faktörü.
   * *Uzaktan Algılama & İklim:* Sentinel-2 MSI (10 m NDVI, NDBI, yüzey albedosu), Landsat 8/9 TIRS (Yüzey Sıcaklığı / LST anomalisi), bölgesel güneş ışınımı (GHI) ve yıllık yağış verisi.
   * *Yapısal & Ekonomik Parametreler:* Çatı statik yük kapasitesi sınıfı, birim GES/yeşil çatı CAPEX-OPEX maliyetleri ve elektrik birim tarifesi.
2. **İşlem ve AI Karar Katmanı (Python):**
   * `physics.py`: Eğim/azimut ışınım transpozisyonu, NOCT tabanlı standart vs. biyosolar hücre sıcaklığı modeli, $\gamma = -0,0040\,/^\circ\text{C}$ ısıl güç düzeltmesi, yüzey akış ($C_{\text{std}}=0,88 \rightarrow C_{\text{bio}}=0,32$) su tutumu ve $\text{tCO}_2\text{e}$ azaltım hesabı.
   * `recommender.py`: Çok kriterli açıklanabilir skorlama (0–100), statik/eğim güvenlik kısıt çözücüsü, faktör katkı ayrıştırması (XAI attribution) ve 0-1 Sırt Çantası / Marjinal Fayda portföy optimizasyonu.
   * *Hatalı Çıktı & İnsan Kontrolü:* Fiziksel sınır aşımı (ör. yetersiz statik yük veya aşırı gölge) durumunda AI skoru ne olursa olsun kural tabanlı güvenlik kilidi (hard safety guardrail) devreye girer ve mühendis onayına uyarı bayrağı üretir.
3. **Çıktı ve Görselleştirme Katmanı:**
   * Yerel REST API (`src/server.py`), toplu analiz CLI aracı (`src/cli.py`), CBS yazılımlarına doğrudan aktarılabilen `scored_roofs.geojson`, yatırım sıralama tablosu `priority_ranking.csv` ve sıfır harici bağımlılıklı interaktif 2.5B Web Karar Destek Arayüzü (`web/`).

### Veri Güvenliği, KVKK ve Ölçeklenebilirlik
Platform yalnızca fiziksel bina çatısı geometrisi ve çevresel uydu katmanlarıyla çalışır; **kişisel veri (PII) işlemez** ve KVKK ile tam uyumludur. Modüler mikro-servis mimarisi PostGIS uzamsal indeksleme (R-Tree/GiST) ve Turkcell Egemen Bulut altyapısı üzerinde ilçe/il ölçeğinde yüz binlerce binaya yatay ölçeklenebilir.

* **Açık Kaynak Kod Deposu ve Mimari Dokümantasyon:** https://github.com/aycidil/biosolartwin

---

## 6. Pazar Potansiyeli, Rekabet ve İş Modeli
*(Resmî Şablon Limiti: Azami 2.400 Karakter)*

### Pazar Büyüklüğü (Örnek / Tahmini Sektörel Ölçeklendirme — TAM / SAM / SOM)
* **TAM (Küresel Kentsel GES & Yeşil Çatı Dijital Planlama + IoT Pazarı):** Küresel akıllı şehir enerji/iklim karar destek yazılımları ve biyosolar çatı mühendislik analitiği segmenti.
* **SAM (Türkiye Kurumsal, Endüstriyel ve Kamusal Çatı Pazarı):** Türkiye'deki ~400+ Organize Sanayi Bölgesi, 81 il ve büyükşehir belediyeleri, 200+ üniversite kampüsü, veri merkezleri, AVM ve lojistik tesisleri.
* **SOM (İlk 24 Ay Hedef Pazar):** İstanbul ve Marmara Bölgesi'ndeki büyükşehir/ilçe belediyeleri, ilk 25 yeşil OSB, üniversite kampüsleri ve **Turkcell Veri Merkezleri / Teknoloji Plazaları**.

### Rekabet Üstünlüğü
Yabancı güneş yazılımları (Aurora Solar, HelioScope) tekil bina PV dizilimine odaklanır ve yeşil çatı termal/hidrolojik sinerjisini hesaplamaz; klasik CBS danışmanlıkları ise aylar süren manuel rapor üretir. **BioSolarTwin**, kentsel ölçekte **Enerji + Su + İklim + Finans** optimizasyonunu dakikalar içinde yapan ilk yerel dijital ikizdir.

### Gelir Modeli ve Turkcell Sinerjisi
1. **B2B / B2G SaaS Aboneliği:** Belediye, OSB ve kurumsal kampüslere bina/$\text{km}^2$ kotasına göre yıllık karar destek lisansı.
2. **İHA 3B Dijital İkiz Tarama Paketi:** Yüksek hassasiyetli çatı fotogrametri/termal haritalama proje bedeli.
3. **Turkcell NB-IoT Donanım + Telemetri Paketi:** Kurulum sonrası çatı nemi, panel altı sıcaklığı ve su tutumunu doğrulayan düşük güç tüketimli NB-IoT sensör aboneliği (ESG / Sürdürülebilirlik raporlaması için doğrulanmış veri).

---

## 7. Mevcut Gelişim Durumu, Testler ve Başarı Kriterleri
*(Resmî Şablon Limiti: Azami 2.000 Karakter)*

### Mevcut Prototip (MVP) Durumu
Projenin uçtan uca çalışan yerel/offline **MVP prototipi tamamlanmıştır**:
* **Çalışan Modüller:** 14 farklı bina tipolojisini (veri merkezi, fakülte binası, spor salonu, depo, eski kâgir yapı, gölgeli blok vb.) içeren **örnek/sentetik kampüs GeoJSON veri seti**; 3B gölge/eğim düzeltmeli PV ve biyosolar evapotranspirasyon soğutma fizik motoru; açıklanabilir 4 sınıflı karar ve bütçe optimizasyon motoru; CLI raporlayıcı; yerel REST API ve interaktif 2.5B web simülasyon arayüzü + otomatik birim testleri (`unittest`).

### Örnek / Sentetik Demo Veri Seti Bulguları (14 Binalık Kampüs Senaryosu)
Sentetik doğrulama senaryosunda (`data/synthetic_campus_roofs.geojson`):
* Uygun çatılarda biyosolar hibrit kurulum, standart çatı GES'e kıyasla yaz pik hücre sıcaklığını ortalama **6,8 °C düşürmekte** ve yıllık elektrik üretiminde **+%4,7 ile +%6,4 arasında ek biyosolar soğutma kazancı** sağlamaktadır *(örnek/sentetik model çıktısı)*.
* Kampüs genelinde yıllık **~18.000+ $\text{m}^3$ yağmur suyu** kanalizasyon/taşkın şebekesine binmeden çatıda tutulmakta ve yüzlerce $\text{tCO}_2\text{e}$ emisyon azaltımı modellenmektedir *(örnek/sentetik model çıktısı)*.
* Statik yük kapasitesi düşük ($< 110\text{ kg/m}^2$) depolarda güvenlik kilidi devreye girerek binayı otomatik olarak hafif *Standart GES* sınıfına yönlendirmektedir.

### Başarı Göstergeleri (KPI)
* Çatı düzlemi ve engel alanı çıkarım doğruluğu (**IoU $\ge \%88$**),
* Saha/literatür biyosolar PV üretim verisiyle model hata payı (**MAPE $\le \%8$**),
* 1.000 binalık bir ilçe/OSB portföyünün analiz süresi (**$< 15$ saniye**),
* Ön fizibilite saha keşif maliyetinde **%60+ tasarruf**.

---

## 8. Yol Haritası ve Risk Yönetimi
*(Resmî Şablon Limiti: Azami 1.500 Karakter)*

### Geliştirme ve Pazara Çıkış Yol Haritası
* **Faz 1 (Aralık 2026 – 15 Ocak 2027 | Başvuru & MVP):** Sentetik/açık veri tabanlı fizik motoru, XAI portföy optimizasyonu, interaktif 2.5B web arayüzü ve başvuru paketinin teslimi *(Tamamlandı)*.
* **Faz 2 (Şubat – Mart 2027 | Gerçek Saha Kalibrasyonu):** İTÜ Ayazağa Kampüsü'nde seçilecek örnek bir çatı için İHA fotogrametrik 3B model + Sentinel-2/Landsat LST zaman serisi kalibrasyonu ve PostGIS entegrasyonu.
* **Faz 3 (Nisan – Mayıs 2027 | Yarı Final & Final Pilotu):** Örnek bir Turkcell Veri Merkezi / Santral Binası çatısı için dijital ikiz vaka analizi ve prototip NB-IoT sıcaklık/nem sensör telemetri entegrasyonu ile jüri final sunumu.

### Riskler ve Önlem Matrisi

| Risk Alanı | Tanımlanan Risk | Azaltma Önlemi / Alternatif Plan |
| :--- | :--- | :--- |
| **Yapısal / Statik Risk** | Eski binaların yaş yeşil çatı yükünü taşıyamaması | Kural tabanlı zorunlu statik yük eşiği (`110 kg/m²`) ve otomatik ultra-hafif GES veya "Uygun Değil" yönlendirmesi + statik mühendis onay uyarısı |
| **Veri Çözünürlüğü** | Uydu termal görüntüsünün (Landsat TIRS) bina bazında kaba kalması | Sentinel-2 10 m NDVI/albedo ile keskinleştirme (thermal sharpening) ve yüksek öncelikli çatılarda İHA termal/RGB uçuş doğrulaması |
| **Finansal CAPEX** | Biyosolar ilk yatırım maliyetinin standart GES'ten yüksek olması | Bütçe kısıtlı optimizasyonla yalnızca ısı adası + taşkın + PV kazancı en yüksek çatılara biyosolar, diğerlerine standart GES hibrit portföyü önerilmesi |
