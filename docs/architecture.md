# BioSolarTwin — Sistem Mimarisi ve Teknik Tasarım Dokümanı

Bu doküman, **BioSolarTwin** platformunun uçtan uca yazılım ve mekânsal veri mimarisini, fiziksel/matematiksel hesaplama katmanını, kullanılan açık ve sentetik veri kaynaklarını, mühendislik sınırlılıklarını ve güvenlik/KVKK tasarım ilkelerini tanımlar.

---

## 1. Yüksek Seviyeli Sistem Mimarisi

Platform, **çevrimdışı (offline) sıfır bağımlılıklı yerel prototip modu** ile **bulut/PostGIS kurumsal ölçekleme modu** arasında aynı çekirdek fizik ve karar motorunu paylaşacak şekilde 4 katmanlı olarak tasarlanmıştır:

```mermaid
flowchart LR
    subgraph L1["1. Mekansal ve Cevresel Veri Katmani"]
        D1["3B Fotogrametri / LiDAR (DSM, DTM, Egim, Baki, Engel)"]
        D2["Uydu Katmanlari (Sentinel-2 NDVI/Albedo, Landsat 8-9 LST)"]
        D3["Iklim ve Yapi Verisi (GHI Isinim, Yagis, Statik Yuk Sinifi)"]
        D4["Opsiyonel Saha Telemetrisi (Turkcell NB-IoT Sicaklik/Nem)"]
    end

    subgraph L2["2. Mekansal On Isleme ve Veri Hatti"]
        P1["Bina Cati Segmentasyonu ve 3B Golge Matrisi"]
        P2["Bina Bazli Zonal Istatistik (GeoJSON / PostGIS)"]
    end

    subgraph L3["3. Fizik-Bilgili Simülasyon ve XAI Karar Motoru"]
        E1["physics.py: Standart vs Biyosolar PV Hucre Sicakligi ve MWh"]
        E2["physics.py: Yagmur Suyu Tutumu, HVAC ve Karbon Modeli"]
        E3["recommender.py: Statik Guvenlik Kilidi ve 4 Sinifli XAI Skorlama"]
        E4["recommender.py: Butce Kisitli Portfoy Optimizasyonu"]
    end

    subgraph L4["4. Sunum, API ve Karar Destek Arayuzu"]
        U1["src/cli.py: Toplu Analiz (GeoJSON, CSV, JSON Rapor)"]
        U2["src/server.py: Yerel REST API (/api/roofs, /api/optimize)"]
        U3["web/: Interaktif 2.5B Harita ve Senaryo Simulatoru"]
    end

    D1 --> P1
    D2 --> P2
    D3 --> P2
    D4 -.->|"Kalibrasyon"| E1
    P1 --> P2
    P2 --> E1
    P2 --> E2
    E1 --> E3
    E2 --> E3
    E3 --> E4
    E4 --> U1
    E4 --> U2
    U2 --> U3
```

---

## 2. Veri Akışı ve Hesaplama Modeli Detayları

### 2.1. 3B Kullanılabilir Çatı Alanı ve Işınım Transpozisyonu
Ham bina taban alanı ($A_{\text{gross}}$) doğrudan güneş paneli kurulumuna uygun değildir. Fotogrametrik nokta bulutu / DSM analizinden elde edilen parapet, baca, asansör kulesi ve HVAC üniteleri oranı ($r_{\text{obs}}$) ile çatı geometrisi yerleşim katsayısı ($\kappa_{\text{pack}} \approx 0,68\text{–}0,78$) ve 3B gölgeleme kaybı ($s_{\text{3D}}$) kullanılarak efektif PV alanı ve efektif yeşil çatı alanı hesaplanır:

$$A_{\text{veg}} = A_{\text{gross}} \cdot (1 - r_{\text{obs}})$$

$$A_{\text{pv}} = A_{\text{veg}} \cdot \kappa_{\text{pack}} \cdot (1 - 0,5 \cdot s_{\text{3D}})$$

Çatı eğimi ($\beta$) ve güney yönünden ($180^\circ$) azimut sapmasına ($|\phi - 180^\circ|$) göre düzlem içi efektif yıllık güneş ışınımı ($H_{\text{eff}}$, $\text{kWh/m}^2/\text{yıl}$):

$$H_{\text{eff}} = \text{GHI} \cdot f_{\text{tilt,az}}(\beta, \phi) \cdot (1 - s_{\text{3D}})$$

### 2.2. Isıl Verim Kaybı (Thermal Derating) ve Biyosolar Evapotranspirasyon Soğutması
Kristal silisyum PV panellerde standart test koşulları ($T_{\text{STC}} = 25\,^\circ\text{C}$) üzerindeki hücre sıcaklığı, panel gücünü $\gamma \approx -0,0040\,/^\circ\text{C}$ katsayısıyla düşürür:

* **Standart Çatı Hücre Sıcaklığı (Gündüz Üretim Ağırlıklı Ort. Pik):**
  $$T_{\text{cell,std}} = T_{\text{amb,eff}} + \Delta T_{\text{UHI}} + \frac{\text{NOCT} - 20}{800} \cdot G_{\text{eff}}$$
  Burada $\Delta T_{\text{UHI}}$, uydu termal bandından (Landsat LST) okunan binanın çevreye kıyasla yüzey ısı adası anomalisidir.

* **Biyosolar Çatı Hücre Sıcaklığı:**
  Ekstansif sedum/bitki katmanının evapotranspirasyon (gizli ısı transferi) ve yüksek albedo etkisi, panel altı mikro-iklim sıcaklığını $\Delta T_{\text{bio}} \in [4,5\,^\circ\text{C},\; 8,5\,^\circ\text{C}]$ aralığında düşürür:
  $$T_{\text{cell,bio}} = T_{\text{cell,std}} - \Delta T_{\text{bio}}$$

* **Yıllık Elektrik Üretimi Karşılaştırması:**
  $$E_{\text{std}} = A_{\text{pv}} \cdot H_{\text{eff}} \cdot \eta_{\text{STC}} \cdot \text{PR}_0 \cdot \left[1 + \gamma \cdot \max(0,\; T_{\text{cell,std}} - 25)\right]$$
  $$E_{\text{bio}} = A_{\text{pv}} \cdot H_{\text{eff}} \cdot \eta_{\text{STC}} \cdot \text{PR}_0 \cdot \left[1 + \gamma \cdot \max(0,\; T_{\text{cell,bio}} - 25)\right]$$

Böylece $\Delta E_{\text{synergy}} = E_{\text{bio}} - E_{\text{std}}$ değeri, doğrudan yeşil çatının güneş paneline kazandırdığı **net biyosolar soğutma enerjisini** verir.

### 2.3. Yağmur Suyu Tutumu, Bina Yalıtım Tasarrufu ve Karbon Azaltımı
* **Yıllık Yağmur Suyu Tutumu ($\text{m}^3/\text{yıl}$):** Çıplak membran/beton çatıda yüzey akış katsayısı $C_{\text{bare}} \approx 0,88$ iken ekstansif biyosolar substrat katmanında $C_{\text{bio}} \approx 0,32$'ye düşer. Yıllık yağış yüksekliği $P$ ($\text{m/yıl}$) için şebekeden çekilen taşkın yükü azaltımı:
  $$V_{\text{storm}} = A_{\text{veg}} \cdot P \cdot (C_{\text{bare}} - C_{\text{bio}})$$
* **Bina İklimlendirme (HVAC) Tasarrufu:** Bitki ve toprak katmanının ek ısıl direnci ($R$-değeri) ve yazın çatı yüzey sıcaklığındaki düşüş sayesinde bina soğutma/ısıtma yükünde birim alan başına yıllık tasarruf modellenir.
* **Karbon Azaltımı ($\text{tCO}_2\text{e}/\text{yıl}$):** Şebeke elektrik emisyon faktörü ($0,44\text{ kgCO}_2/\text{kWh}$ — Türkiye ulusal şebeke referans mertebesi) $\times$ üretilen temiz elektrik + HVAC enerji tasarrufu + bitkisel biyokütle karbon tutumu toplamıdır.

### 2.4. Kural Tabanlı Güvenlik Kilidi + Açıklanabilir AI (XAI) Karar Motoru
Sistem "kara kutu" tahmin yapmaz; iki aşamalı hibrit bir karar mimarisi çalıştırır:
1. **Zorunlu Mühendislik Güvenlik Kısıtları (Hard Guardrails):**
   * Eğer çatı eğimi $\beta > 35^\circ$ veya 3B gölgeleme $s_{\text{3D}} > 0,48$ ya da statik ek yük kapasitesi $< 25\text{ kg/m}^2$ ise $\rightarrow$ **`NOT_SUITABLE` (Uygun Değil)**.
   * Eğer statik yük kapasitesi $\ge 25\text{ kg/m}^2$ ancak suya doygun ekstansif yeşil çatı + panel eşiği olan $110\text{ kg/m}^2$'nin altındaysa $\rightarrow$ yeşil çatı elenir, güneş verimi yeterliyse **`STANDARD_PV` (Standart Hafif GES)** atanır.
   * Eğer gölgeleme yüksek ($0,32 < s_{\text{3D}} \le 0,48$) fakat statik kapasite $\ge 110\text{ kg/m}^2$ ve ısı adası/taşkın riski yüksekse $\rightarrow$ **`EXTENSIVE_GREEN_ROOF` (Ekstansif Yeşil Çatı — Su & İklim Öncelikli)** atanır.
2. **Çok Kriterli Açıklanabilir Skorlama (0–100) ve Portföy Optimizasyonu:**
   * Uygun binalar için 4 normalize alt skor hesaplanır: **Güneş & Biyosolar Sinerji (%35)**, **Termal Isı Adası Aciliyeti (%25)**, **Hidrolojik Taşkın Azaltımı (%20)** ve **Finansal Yatırım Verimliliği / NPV (%20)**.
   * Her karar kartında bu 4 bileşenin puana yaptığı katkı yüzdesel olarak kullanıcıya açıklanır.
   * **Bütçe Optimizatörü:** Kullanıcının belirlediği toplam yatırım bütçesi ($B_{\text{max}}$) altında birim yatırım başına bileşik fayda yoğunluğu en yüksek projeleri seçerek optimal uygulama fazını oluşturur.

---

## 3. Açık ve Sentetik Veri Kaynakları

Prototip ve üretim fazlarında hiçbir ücretli veya kapalı API anahtarı zorunlu değildir:

| Veri Katmanı | MVP / Offline Demo Kaynağı (`data/`) | Saha / Üretim Fazı Açık Veri Kaynağı | Lisans / Erişim |
| :--- | :--- | :--- | :--- |
| **Bina Ayak İzleri** | `synthetic_campus_roofs.geojson` (14 sentetik bina poligonu) | OpenStreetMap (OSM) / Belediye Açık CBS Portalı | Açık (ODbL / Kamu Açık Veri) |
| **3B Çatı Geometrisi (DSM/DTM)** | Sentetik LiDAR/fotogrametri öznitelikleri (eğim, bakı, engel, gölge) | SHGM İHA-1 fotogrametrik uçuş (OpenDroneMap / Metashape) | Ekip İHA üretimi / Açık araçlar |
| **Yüzey Sıcaklığı (LST) & NDVI** | Sentetik yaz pik LST anomalisi ($+1,8\text{–}7,4\,^\circ\text{C}$) ve albedo | USGS Landsat 8/9 TIRS L2 & Copernicus Sentinel-2 L2A | Ücretsiz / Açık (NASA/ESA) |
| **Güneş Işınımı & Yağış** | İstanbul iklim normalleri ($\text{GHI}\approx 1.490\text{ kWh/m}^2$, $P=815\text{ mm}$) | EU JRC PVGIS & ECMWF ERA5 / MGM İklim Normalleri | Ücretsiz / Açık |
| **Canlı Saha Kalibrasyonu** | Simüle edilmiş sensör kalibrasyon katsayısı | Turkcell NB-IoT çatı yüzey sıcaklığı & toprak nemi düğümü | Faz 3 Pilot Donanım |

> **Veri Etiği Notu:** Depodaki `data/synthetic_campus_roofs.geojson` dosyası tamamen **örnek/sentetik** olarak üretilmiştir; hiçbir gerçek kurumun gizli statik raporunu veya kişisel veriyi içermez.

---

## 4. Model Sınırlılıkları ve Mühendislik Varsayımları

1. **Ön Fizibilite Niteliği (Statik Mühendislik Onayı):** Platformdaki statik yük kontrolü, bina taşıyıcı tipolojisi ve yapım yılına dayalı bir **ön eleme (pre-screening)** filtresidir. Uygulama öncesinde mutlaka inşaat mühendisi tarafından yerinde statik proje tahkiki yapılmalıdır.
2. **Yıllık/Mevsimlik Toplulaştırma:** MVP fizik motoru, hızlı portföy taraması için saatlik 8.760 adım yerine güneşlenme ağırlıklı efektif yaz/yıllık parametrelerle çalışır; Faz 2'de seçilen öncelikli çatılar için saatlik ışınım ve gölge izleme (ray-casting) modülü çalıştırılır.
3. **Bitki Su İhtiyacı:** İstanbul gibi yazları kurak Akdeniz-geçiş iklimlerinde ekstansif *Sedum* türleri kuraklığa dayanıklı olsa da temmuz-ağustos pik sıcaklığında maksimum evapotranspirasyon soğutması için çatıda biriktirilen yağmur suyundan damla/nem takviyesi yapılması önerilir.

---

## 5. Güvenlik, Gizlilik ve KVKK Notları

* **Kişisel Veri (PII) İşlenmemesi:** Sistem yalnızca bina poligonları, çatı fiziksel parametreleri ve uydu pikselleri ile çalışır. Ev/iş yeri sahiplerine ait kimlik, iletişim veya abonelik verisi tutulmaz; bu sayede **6698 sayılı KVKK** açısından kişisel veri riski minimize edilmiştir.
* **İHA Uçuş ve Mahremiyet Kuralları (Faz 2):** Gerçek saha İHA çekimlerinde SHGM İHA-1 uçuş izin prosedürlerine uyulur; ortofoto/nokta bulutu işleme hattında bina cepheleri/pencereleri ve sokak seviyesindeki insan/araç detayları kırpılarak yalnızca çatı düzlemleri saklanır.
* **Uygulama Güvenliği:** Yerel REST API (`src/server.py`) yalnızca salt-okunur analiz uç noktaları sunar, girdi parametrelerinde tip/aralık doğrulaması yapar (`budget >= 0`, geçerli bina kimliği), harici betik çalıştırmaz ve kurumsal dağıtımlarda **Turkcell Egemen Bulut (Sovereign Cloud)** üzerinde izole konteyner olarak çalışmaya uygundur.
