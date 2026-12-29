# Proje Seçim Analizi ve Stratejik Karar Raporu

**Yarışma:** Turkcell Yarının Teknoloji Liderleri Proje Yarışması (2026–2027 Dönemi, Son Başvuru: 15 Ocak 2027)  
**Ekip:** İTÜ Geomatik Mühendisliği Çekirdek Ekibi (Ayça İdil Özbek, Aziz Er, Ömer Coşar, Sude Şuara Karakuş)  
**Seçilen Final Projesi:** **BioSolarTwin** — *3B Nokta Bulutu, Uydu Termal Analizi ve Açıklanabilir Yapay Zekâ Destekli Biyosolar (Yeşil + Güneş) Çatı Dijital İkiz ve Yatırım Karar Destek Platformu*

---

## 1. Ekip Yetkinlik Özeti ve Stratejik Konumlandırma

Dört kişilik Geomatik Mühendisliği ekibi, standart yazılım ekiplerinde nadir bulunan **fiziksel dünya verisini (3B LiDAR/İHA fotogrametri, Sentinel-2/Landsat uydu görüntüleri, PostGIS mekânsal topoloji) karar destek yapay zekâsına dönüştürme** gücüne sahiptir:

| Ekip Üyesi | Çekirdek Uzmanlık ve Ayırt Edici Deneyim |
| :--- | :--- |
| **Ayça İdil Özbek** | CBS, Sentinel-2/Landsat uzaktan algılama, güneş enerjisi (GES Academy) ve biyosolar/yeşil çatı analizi, SHGM İHA-1 pilot lisansı, Python/Django/SQL, Enerjisa & Womentum 2026 İnovasyon İkinciliği, kentsel planlama ve afet/risk perspektifi |
| **Aziz Er** | 3B fotogrametri, LiDAR/İHA nokta bulutu işleme, DSM/DTM üretimi, çatı düzlemi/eğim/bakı/engel (baca, parapet, HVAC) segmentasyonu ve 3B gölgeleme simülasyonu |
| **Ömer Coşar** | Mekânsal veri mühendisliği (PostGIS, GeoPandas), çok katmanlı raster-vektör veri füzyonu, çok kriterli karar analizi (MCDA) ve açıklanabilir yapay zekâ/optimizasyon modellemesi |
| **Sude Şuara Karakuş** | İnteraktif 2.5B/3B web harita görselleştirme, kartografik hikâyeleştirme, teknik dokümantasyon, kullanıcı deneyimi (UX) ve jüri sunum tasarımı |

Turkcell jürisinde hem **üst düzey iş/ürün liderleri** (Turkcell CEO ve GMY'ler, HBR Türkiye GYY), hem **bilimsel Ar-Ge otoritesi** (TÜBİTAK Başkan Yardımcısı), hem de **açıklanabilir yapay zekâ ve mühendislik uzmanları** (TAZI AI Kurucu Ortağı, Bağımsız Mühendislik Danışmanı) yer almaktadır. Bu nedenle seçilecek proje:
1. Sadece bir "fikir sunumu" değil, **çalışan, matematiksel/fiziksel temeli sağlam bir prototipe (MVP)** sahip olmalı,
2. Turkcell'in kendi altyapısında (veri merkezleri, santral binaları, plazalar) veya B2B/B2G müşterilerinde (belediyeler, OSB'ler, kampüsler + NB-IoT sensör ekosistemi) **doğrudan ticarileşebilir** olmalı,
3. Gizli kurumsal veriye veya kış mevsiminde toplanamayacak saha verisine bağımlı olmadan **açık/sentetik verilerle hemen doğrulanabilir** olmalıdır.

---

## 2. Üç Aday Proje Fikrinin Tanımı

### Aday 1: BioSolarTwin — 3B Biyosolar (Yeşil + Güneş) Çatı Dijital İkiz ve Karar Destek Platformu *(SEÇİLEN PROJE)*
* **Resmî Yarışma Temaları:**
  * **1. Tercih:** Enerji, İklim ve Yeşil Teknolojiler
  * **2. Tercih:** Akıllı Şehirler, IoT ve Mobilite
  * **3. Tercih:** Yapay Zekâ, Veri Bilimi ve Akıllı Sistemler
* **Problem:** Kentsel ve endüstriyel çatılarda klasik güneş panelleri (GES), yaz aylarında çatı yüzey sıcaklığının 65–75 °C'ye ulaşması nedeniyle %10–18 arasında ısıl verim kaybı yaşar (25 °C STC üzerinde her 1 °C artışta ~%0,40 güç kaybı). Aynı zamanda yoğun yapılaşmış kentlerde kentsel ısı adası (UHI) bina soğutma tüketimini artırır ve geçirimsiz çatılar ani yağışlarda sel/taşkın yükü oluşturur. **Biyosolar çatı** (ekstansif yeşil çatı bitki örtüsü + PV panel entegrasyonu), bitkisel evapotranspirasyon (buharlaşma-terleme) ile panel altı sıcaklığı 5–9 °C düşürerek elektrik üretimini artırır, yağmur suyunu tutar ve yalıtım sağlar. Ancak kurumlar ve belediyeler binlerce bina arasından hangi çatıya **Biyosolar Hibrit**, hangisine **Standart GES**, hangisine **Sadece Yeşil Çatı** kurulacağını 3B engel/gölge, statik yük ve termal stres bazında analiz edememektedir.
* **Çözüm:** 3B fotogrametri/LiDAR çatı geometrisi (eğim, bakı, parapet/baca gölgesi), uydu termal yüzey sıcaklığı (LST) ve hidrolojik akış modellerini birleştiren; her bina için *Standart GES vs. Biyosolar Çatı* enerji/su/karbon/ROI farkını hesaplayan ve bütçe kısıtı altında en yüksek getirili çatı portföyünü açıklanabilir yapay zekâ ile seçen karar destek platformu (+ opsiyonel Turkcell NB-IoT mikro-iklim doğrulama katmanı).

---

### Aday 2: TowerGuard 3D — 5G Baz İstasyonu ve Kritik Haberleşme Altyapıları İçin Afet & Görüş Hattı (LoS) Dijital İkizi
* **Resmî Yarışma Temaları:** Yeni Nesil Haberleşme ve Ağ Teknolojileri (1. Tercih) / Havacılık, Uzay ve Çift Kullanımlı Teknolojiler (2. Tercih)
* **Problem:** Deprem, heyelan ve taşkın anlarında baz istasyonu kulelerinin zemin riski ile 5G yüksek frekanslı bağlantıların (mmWave / mikrodalga link) 3B bina ve bitki örtüsü engelleri nedeniyle yaşadığı görüş hattı (Line-of-Sight) kayıpları.
* **Çözüm:** DEM/DSM nokta bulutu, Sentinel-1 InSAR zemin deformasyonu ve taşkın katmanlarıyla baz istasyonu lokasyonlarının fiziksel dayanıklılık ve 3B Fresnel görüş hattı analizini yapan ağ planlama aracı.
* **Darboğaz ve Riskler:** Gerçek baz istasyonu koordinatları, anten azimut/tilt açıları ve şebeke topolojisi BTK ve operatör nezdinde gizli ticari/güvenlik verisidir. Ayrıca jüri değerlendirmesinde RF sinyal yayılımı (elektromanyetik propagasyon) tartışması Geomatik ekibini kendi çekirdek uzmanlık alanının dışına çekme riski taşır.

---

### Aday 3: AgroSense Drone-to-Cloud — İHA Fotogrametrisi ve Sentinel-2 Füzyonu ile Hassas Sulama ve Rekolte Karar Sistemi
* **Resmî Yarışma Temaları:** Akıllı Tarım, Gıda ve Biyoteknoloji (1. Tercih) / Yapay Zekâ, Veri Bilimi ve Akıllı Sistemler (2. Tercih)
* **Problem:** Tarımsal sulamada su israfı ve uydu görüntülerinin (10 m çözünürlük) parsel içi mikro-stres bölgelerini yakalamakta yetersiz kalması.
* **Çözüm:** İHA multispektral/RGB fotogrametrik bitki boyu modeli (CHM) ile Sentinel-2 zaman serisini (NDVI/NDWI) kalibre ederek parsel bazlı sulama reçetesi üreten platform.
* **Darboğaz ve Riskler:** Öğrenci teknoloji yarışmalarında "NDVI tabanlı akıllı tarım/sulama" en yoğun başvuru alan ve özgünlük puanında ayrışması en zor alandır. Ayrıca yarışma başvuru ve değerlendirme takvimi (Ekim–Ocak–Mayıs) kış dönemine denk geldiği için aktif ürün/vejetasyon üzerinde canlı İHA uçuşu ve doğrulama yapmak mevsimsel olarak kısıtlıdır.

---

## 3. Çok Kriterli Karşılaştırma ve Puanlama Matrisi

Her kriter **25 puan** üzerinden (toplam **100 puan**) değerlendirilmiştir:

| Değerlendirme Kriteri (Maks. Puan) | Aday 1: BioSolarTwin *(Biyosolar Çatı Dijital İkizi)* | Aday 2: TowerGuard 3D *(5G Altyapı Afet & LoS)* | Aday 3: AgroSense *(İHA + Uydu Hassas Tarım)* |
| :--- | :---: | :---: | :---: |
| **1. Ekip Uyumu (25)**<br>*Ayça (GES/biyosolar/uzaktan algılama), Aziz (3B çatı/nokta bulutu), Ömer (mekânsal modelleme), Şuara (3B görselleştirme/sunum)* | **25 / 25** | 19 / 25 | 21 / 25 |
| **2. Gerçek Sorun & Ölçülebilir Etki (25)**<br>*Enerji verimi (+%), su tutumu (m³), UHI soğutma (°C), karbon (tCO₂e) ve finansal ROI* | **24 / 25** | 22 / 25 | 20 / 25 |
| **3. Yarışma Kriterlerine & Turkcell Vizyonuna Uyum (25)**<br>*Özgünlük/patent potansiyeli, Turkcell veri merkezleri & B2B/B2G Akıllı Şehir + NB-IoT uyumu* | **24 / 25** | 23 / 25 | 17 / 25 |
| **4. Kısa Sürede Prototiplenebilirlik (25)**<br>*15 Ocak 2027'ye kadar harici API veya gizli veri gerektirmeden çalışan uçtan uca MVP* | **24 / 25** | 16 / 25 | 18 / 25 |
| **TOPLAM PUAN (100)** | **97 / 100** | **80 / 100** | **76 / 100** |

---

## 4. Neden BioSolarTwin Seçildi? (Stratejik Gerekçe)

1. **Ekibin "Haksız Rekabet Avantajı" (Unfair Advantage):** Ayça İdil Özbek'in doğrudan güneş enerjisi (GES Academy), enerji inovasyonu ödülü (Enerjisa & Womentum 2.'liği), uydu analizi (Sentinel-2), kentsel CBS deneyimi ve biyosolar çatı uzmanlığı; Aziz'in 3B fotogrametri/nokta bulutu çatı geometrisi çıkarımı; Ömer'in çok katmanlı mekânsal optimizasyonu ve Şuara'nın görsel karar destek arayüzü **tek bir üründe sıfır zorlama ile birleşmektedir**.
2. **Klasik Güneş Haritalarından Çok Daha Özgün (Buluş/Patent Potansiyeli):** Piyasada yalnızca 2B çatı alanından kaba GES hesabı yapan araçlar vardır; ancak **3B engel/gölge geometrisi + uydu kaynaklı Kentsel Isı Adası (LST) termal kaybı + Biyosolar evapotranspirasyon soğutma kazancı ($\Delta T \rightarrow +\Delta\text{kWh}$) + yağmur suyu taşkın tutumu + statik yük güvenliği** parametrelerini tek bir açıklanabilir optimizasyon motorunda birleştiren yerli bir platform bulunmamaktadır.
3. **Turkcell İçin Çift Yönlü Değer Önerisi:**
   * **İç Müşteri (Turkcell Net-Sıfır & Veri Merkezleri):** Turkcell kendi veri merkezleri, şebeke santral binaları ve ofis plazalarının çatılarında maksimum soğutma ve GES verimi için sistemi hemen kullanabilir.
   * **Dış Ticari Ürün (Turkcell Dijital İş Servisleri + NB-IoT):** Belediyelere, Organize Sanayi Bölgelerine (OSB), hastanelere ve üniversite kampüslerine *"BioSolarTwin Planlama SaaS + Turkcell NB-IoT Çatı Mikro-İklim Sensör Paketi"* olarak satılabilir.
4. **Sıfır Veri Engeli ile Hemen Çalışan Demo:** Gizli telekom verisine veya yaz mevsimi tarla verisine ihtiyaç duymadan; açık uydu parametreleri ve sentetik/örnek 3B kampüs bina verisiyle çevrimdışı (offline) olarak jüri önünde saniyeler içinde canlı simülasyon ve bütçe optimizasyonu çalıştırabilir.
