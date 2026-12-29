# BioSolarTwin — 3B Biyosolar Çatı Dijital İkiz ve Yatırım Karar Destek Platformu

**Turkcell Yarının Teknoloji Liderleri Yarışması (2026–2027) Başvuru ve MVP Paketi**  
**Ekip:** Ayça İdil Özbek, Aziz Er, Ömer Coşar, Sude Şuara Karakuş *(İTÜ Geomatik Mühendisliği)*

---

## Proje Özeti

**BioSolarTwin**; 3B fotogrametri/LiDAR çatı geometrisi (eğim, bakı, parapet/baca engelleri ve 3B gölgeleme), uydu termal yüzey sıcaklığı (Landsat LST Kentsel Isı Adası anomalisi) ve hidrolojik yüzey akış modellerini fizik-bilgili **Açıklanabilir Yapay Zekâ (XAI)** karar motorunda birleştiren kentsel bir dijital ikiz platformudur.

Kampüs, belediye, Organize Sanayi Bölgesi (OSB) ve veri merkezi binalarının çatılarını analiz ederek:
1. Yaz aylarında aşırı ısınan çatılarda **Biyosolar (Ekstansif Yeşil Çatı + GES)** kurulumunun bitkisel evapotranspirasyon soğutmasıyla sağladığı **ekstra PV elektrik üretimini ($+\Delta\text{MWh/yıl}$)**, **yağmur suyu tutumunu ($\text{m}^3/\text{yıl}$)** ve **bina yalıtım kazancını** hesaplar.
2. **Zorunlu Statik ve 3B Mühendislik Güvenlik Kilitleri** ile her binayı 4 sınıftan birine (*Biyosolar Hibrit, Standart Hafif GES, Ekstansif Yeşil Çatı, Uygun Değil*) atar.
3. Belirlenen **yatırım bütçesi (CAPEX)** altında maksimum enerji ve iklim getirisi sağlayan bina portföyünü optimize eder.

> **Örnek / Sentetik Veri Bildirimi:** Bu depodaki `data/synthetic_campus_roofs.geojson` veri seti ve üretilen tüm metrikler **örnek/sentetik demo verisidir**; gerçek kişi veya kurum gizli verisi içermez. Sistem harici hiçbir API anahtarı veya internet bağlantısı gerektirmeden **%100 yerel/çevrimdışı (offline)** çalışır.

---

## Klasör Yapısı

```text
biosolartwin/
├── README.md
├── docs/
│   ├── project_selection.md      # 3 aday proje karşılaştırması, puanlama ve seçim gerekçesi
│   ├── proposal_tr.md            # Resmî başvuru dokümanı (8 zorunlu bölüm) uyumlu proje teklifi
│   ├── architecture.md           # Sistem mimarisi, fiziksel denklemler, açık veri ve KVKK notları
│   ├── team_roles.md             # 4 kişilik görev dağılımı, şartname uyum planı ve teslim takvimi
│   └── pitch_and_demo.md         # 3 dakikalık sunum akışı, canlı demo senaryosu ve jüri Q&A
├── data/
│   └── synthetic_campus_roofs.geojson   # 14 sentetik kampüs/sanayi binası 3B + termal GeoJSON verisi
├── outputs/                      # CLI çalıştırıldığında üretilen GeoJSON, CSV ve JSON raporlar
├── src/
│   ├── __init__.py
│   ├── models.py                 # Veri modelleri ve simülasyon parametreleri
│   ├── physics.py                # 3B gölge/eğim düzeltmeli PV, biyosolar soğutma ve hidroloji motoru
│   ├── recommender.py            # Açıklanabilir XAI karar motoru, güvenlik kilitleri ve bütçe optimizasyonu
│   ├── cli.py                    # Yerel toplu analiz ve CBS çıktı üretici (GeoJSON / CSV / JSON)
│   └── server.py                 # Sıfır bağımlılıklı yerel HTTP & REST API sunucusu
├── web/
│   ├── index.html                # İnteraktif 2.5B Biyosolar Çatı Dijital İkiz Karar Destek Arayüzü
│   ├── styles.css                # Arayüz stilleri
│   └── app.js                    # 2.5B izometrik harita, simülatör ve bağımsız offline yedek motor
└── tests/
    └── test_engine.py            # Otomatik birim ve entegrasyon testleri (unittest)
```

---

## Hızlı Başlangıç ve Çalıştırma Talimatları (Sıfır Kurulum / Offline)

Proje **yalnızca Python 3 standart kütüphanesi** (`Python 3.10+`) ve saf HTML5/SVG/JS kullandığı için `pip install` veya harici API anahtarı gerektirmez.

### 1. Komut Satırı Toplu Analiz ve CBS Rapor Üretimi (CLI)
14 binalık sentetik kampüs verisini analiz edip `outputs/scored_roofs.geojson` (QGIS/ArcGIS uyumlu), `outputs/priority_ranking.csv` ve `outputs/summary_report.json` dosyalarını üretmek için:

```powershell
cd C:\Users\aycai\.gemini\antigravity\scratch\biosolartwin
python -m src.cli --budget 25000000
```

### 2. İnteraktif 2.5B Web Arayüzü ve Yerel REST API Sunucusu
Yerel simülasyon sunucusunu başlatmak için:

```powershell
cd C:\Users\aycai\.gemini\antigravity\scratch\biosolartwin
python -m src.server --port 8000
```

Ardından tarayıcınızda **`http://127.0.0.1:8000`** adresini açın.
* *Alternatif (Sunucusuz Tam Offline Mod):* Doğrudan `web/index.html` dosyasına çift tıklayarak da gömülü istemci motoru üzerinden arayüzü çalıştırabilirsiniz.

### 3. Birim Testlerini Çalıştırma

```powershell
cd C:\Users\aycai\.gemini\antigravity\scratch\biosolartwin
python -m unittest discover -s tests -v
```
