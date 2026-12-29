# Ekip Görev Dağılımı, Şartname Uyum Stratejisi ve Teslim Takvimi

Bu doküman; **Ayça İdil Özbek, Aziz Er, Ömer Coşar ve Sude Şuara Karakuş**'tan oluşan 4 kişilik Geomatik Mühendisliği ekibinin net modül sorumluluklarını, resmî yarışma şartnamesine uyum stratejisini ve **15 Ocak 2027** son başvuru tarihine kadar olan çalışma takvimini içerir.

---

## 0. Kritik Resmî Şartname Uyarısı ve 4 Kişilik Ekip İçin Uyum Stratejisi

> **ÖNEMLİ RESMÎ KURAL TESPİTİ (`turkcell.com.tr/yarininteknolojiliderleri` & `formland.turkcell.com.tr`):**  
> Yarışmanın resmî Katılım Şartları sayfası, SSS (#8) ve Formland başvuru ekranında şu kural açıkça yer almaktadır:  
> *"Proje ekibi, proje sorumlusu dahil **en fazla 3 kişiden** oluşabilir. Başvurunun geçerli sayılabilmesi için ekibin bu kurala uygun oluşturulması gerekmektedir. Daha fazla üyeyle yapılan başvurular değerlendirmeye alınmayacaktır."*

4 kişilik çekirdek ekibimizin diskalifiye riski yaşamaması ve Taahhütname'deki fikrî mülkiyet beyanlarına (%100 hukuki uyumlulukla) uyması için **iki geçerli başvuru seçeneği** bulunmaktadır:

1. **Seçenek A — Çapraz İkili Başvuru ile 4 Üyenin Tamamının Resmî Yarışmacı Olması *(Önerilen Strateji)*:**
   * Şartnameye göre (SSS #10 ve Katılım Şartları) bir öğrenci **farklı temalarda olmak şartıyla en fazla 3 projede ekip üyesi olabilir** (ancak **Proje Sorumlusu** olarak yalnızca 1 projede görev alabilir).
   * **1. Resmî Başvuru (*Tema 11: Enerji, İklim ve Yeşil Teknolojiler* — BioSolarTwin Ana Platformu):** Proje Sorumlusu: **Ayça İdil Özbek** | Ekip Üyeleri: **Aziz Er**, **Ömer Coşar** (3 kişi).
   * **2. Resmî Başvuru (*Tema 8: Akıllı Şehirler, IoT ve Mobilite* — Kentsel Taşkın & Mikro-İklim NB-IoT Çatı İkizi Modülü):** Proje Sorumlusu: **Sude Şuara Karakuş** | Ekip Üyeleri: çekirdek ekipten 2 üye (3 kişi).
   * *Avantajı:* Dört ekip arkadaşının **tamamı** yarışma sistemine resmî "Yarışmacı" olarak kaydolur, finale kalma şansı ikiye katlanır ve hiçbir ekip üyesi resmî sürecin dışında kalmaz.
2. **Seçenek B — Tek Proje Başvurusu (3 Resmî Yarışmacı + 1 Akademik Proje Danışmanı):**
   * Formland ekranına yalnızca 3 lisans öğrencisi + İTÜ'den 1 öğretim elemanı (**Proje Danışmanı**) girilir. *(Not: Taahhütname s. 2–3 uyarınca, resmî başvuruda yer almayan üçüncü kişilerin proje üzerinde fikrî mülkiyet payı/iddiası bulunmaması şarttır; bu nedenle Seçenek B tercih edilirse yazılı kod/doküman katkılarının yalnızca resmî kayıtlı 3 yarışmacı tarafından üstlenilmesi gerekir.)*

Aşağıdaki iş bölümü, 4 kişilik çekirdek çalışma grubunun uzmanlıklarına göre yapılandırılmıştır.

---

## 1. Ekip Üyeleri ve Modül Sahipliği (RACI)

| Ekip Üyesi | Unvan / Rol | Sorumlu Olduğu Modüller ve Çıktılar | Kod / Doküman Karşılığı |
| :--- | :--- | :--- | :--- |
| **Ayça İdil Özbek** | **Proje Lideri, Enerji & Uzaktan Algılama Mimarı** | • Biyosolar evapotranspirasyon soğutma ve PV ısıl verim kaybı fiziğinin kalibrasyonu<br>• Sentinel-2 (NDVI/albedo) & Landsat LST termal anomali katman tasarımı<br>• İş modeli (TAM/SAM/SOM), Turkcell Veri Merkezi & NB-IoT değer önerisi<br>• Resmî başvuru ve Taahhütname süreç koordinasyonu | `src/physics.py`<br>`docs/proposal_tr.md`<br>`docs/project_selection.md` |
| **Aziz Er** | **3B Fotogrametri & Nokta Bulutu Mühendisi** | • İHA/LiDAR nokta bulutundan DSM/DTM ve 3B çatı düzlemi çıkarım metodolojisi<br>• Çatı eğimi (slope), bakı (azimuth), baca/parapet/HVAC engel oranı ve 3B gölgeleme katsayısı hesabı<br>• Yapısal/statik yük ön-eleme kurallarının mühendislik doğrulaması | `data/synthetic_campus_roofs.geojson` *(3B öznitelikler)*<br>`docs/architecture.md` *(3B Geometri)* |
| **Ömer Coşar** | **Mekânsal Veri Bilimci & AI Modelleme Mühendisi** | • GeoJSON / PostGIS mekânsal veri şeması ve toplu analiz boru hattı<br>• Açıklanabilir Çok Kriterli Karar Motoru (XAI faktör katkı yüzdeleri)<br>• Bütçe kısıtlı (CAPEX) portföy optimizasyon algoritması, REST API ve birim testleri | `src/models.py`<br>`src/recommender.py`<br>`src/cli.py`, `src/server.py`<br>`tests/test_engine.py` |
| **Sude Şuara Karakuş** | **Görselleştirme, UX & Sunum Lideri** | • İnteraktif 2.5B Biyosolar Dijital İkiz web arayüzü ve renk/kartografi dili<br>• Bina karşılaştırma kartları (Standart GES vs. Biyosolar), bütçe simülatörü UX akışı<br>• Resmî `basvuru-dokumani.docx` → PDF mizanpajı ve 3 dk jüri sunum/demo kurgusu | `web/index.html`<br>`web/styles.css`<br>`web/app.js`<br>`docs/pitch_and_demo.md` |

---

## 2. Teslim Takvimi (29 Aralık 2026 – Mayıs 2027)

### Sprint 1: Başvuru ve MVP Paketi Tamamlama *(29 Aralık 2026 – 15 Ocak 2027 | 17 Gün)*

| Tarih Aralığı | İş Paketi | Sorumlu | Teslimat / Doğrulama Kriteri |
| :--- | :--- | :--- | :--- |
| **29 – 31 Aralık 2026** | Proje seçimi onayı, resmî ekip/danışman kurgusunun netleştirilmesi ve MVP iskeletinin ayağa kaldırılması | Tüm Ekip *(Lider: Ayça)* | `docs/project_selection.md` onayı, İTÜ'den Proje Danışmanı hocanın teyidi |
| **1 – 5 Ocak 2027** | 3B çatı geometrisi + termal/hidrolojik fizik parametrelerinin literatür ve İstanbul iklim normalleriyle ince ayarı | Ayça & Aziz | `src/physics.py` ve 14 binalık `synthetic_campus_roofs.geojson` doğrulaması |
| **6 – 9 Ocak 2027** | XAI skorlama ağırlıkları, bütçe optimizasyonu ve birim testlerinin (`unittest`) genişletilmesi | Ömer | `python -m unittest` %100 başarılı, `outputs/priority_ranking.csv` üretimi |
| **10 – 12 Ocak 2027** | İnteraktif 2.5B Web Karar Destek Arayüzü görsel cilası, ekran görüntüleri ve mimari diyagramların son hali | Şuara & Ömer | `web/index.html` offline demo kaydı ve başvuru görselleri |
| **13 – 14 Ocak 2027** | Resmî `basvuru-dokumani.docx` şablonunun karakter sınırlarına birebir kontrol edilerek doldurulması, PDF dönüşümü ve GitHub repo düzeni | Ayça & Şuara | Şablona %100 uyumlu PDF + `README.md` kontrolü |
| **15 Ocak 2027 (En geç 18:00)** | `formland.turkcell.com.tr` üzerinden son kontrollerle başvurunun yüklenmesi *(23:59 son saat yoğunluğuna kalmadan)* | Ayça *(Proje Sorumlusu)* | "Başvurunuz Alındı" ekran görüntüsü ve e-posta teyidi |

---

### Sprint 2: Değerlendirme & Yarı Final Hazırlığı *(16 Ocak – 3 Mayıs 2027)*
* **Şubat 2027 (Aziz & Ayça):** İTÜ Ayazağa Kampüsü'nde izinli örnek bir bina çatısı için gerçek Sentinel-2 / Landsat 8-9 LST zaman serisi ve açık/İHA 3B yüzey modeli ile vaka doğrulaması (Case Study) eklenmesi.
* **Mart 2027 (Ömer & Şuara):** PostGIS uzamsal veritabanı katmanı ve 1.000+ bina ölçeklenebilirlik hız testinin (`< 15 sn`) tamamlanması; 3B bina ekstrüzyon görünümünün zenginleştirilmesi.
* **Nisan 2027 (Tüm Ekip):** Yarı finale kalınması halinde **ıslak imzalı Taahhütname ve İmza Beyannamesi** evraklarının hazırlanıp Turkcell Maltepe Küçükyalı Ofispark adresine kargolanması/teslimi.

### Sprint 3: Final ve Jüri Sahnesi *(3 – 7 Mayıs 2027)*
* **3 – 6 Mayıs 2027:** Canlı offline demo provası (180 saniye kronometreli prova + jüri soru-cevap simülasyonu), örnek bir *Turkcell Veri Merkezi Çatısı* senaryosunun canlı demoya eklenmesi.
* **7 Mayıs 2027:** Final sunumu ve Ödül Töreni.
