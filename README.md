# BioSolarTwin — 3B Biyosolar Çatı Dijital İkiz ve Yatırım Karar Destek Platformu

[![BioSolarTwin CI](https://github.com/aycidil/biosolartwin/actions/workflows/ci.yml/badge.svg)](https://github.com/aycidil/biosolartwin/actions/workflows/ci.yml)
![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B%20(Stdlib%20Only)-3776AB?logo=python&logoColor=white)
![Offline Ready](https://img.shields.io/badge/Offline%20Demo-%25100%20Yerel%20%2F%20API%20Anahtars%C4%B1z-10b981)
![Tema](https://img.shields.io/badge/Tema-Enerji%2C%20%C4%B0klim%20ve%20Ye%C5%9Fil%20Teknolojiler-ffc900)

**Turkcell Yarının Teknoloji Liderleri Yarışması (2026–2027) Proje ve MVP Deposu**  
**Ekip:** Ayça İdil Özbek, Aziz Er, Ömer Coşar, Sude Şuara Karakuş *(İstanbul Teknik Üniversitesi — Geomatik Mühendisliği)*

![BioSolarTwin 2.5B Biyosolar Çatı Dijital İkiz Arayüzü](docs/assets/dashboard_preview.svg)

---

## 1. Proje Özeti

Kentsel ve endüstriyel çatılarda klasik güneş panelleri (GES), yaz aylarında **65–75 °C**'ye ulaşan çatı yüzey sıcaklığı nedeniyle **%10–18 ısıl verim kaybı** yaşarken; geçirimsiz çatılar **Kentsel Isı Adası (UHI)** etkisini ve ani yağışlarda **kentsel taşkın** yükünü büyütmektedir.

**BioSolarTwin**; 3B fotogrametri/LiDAR çatı geometrisi (eğim, bakı, parapet/baca engelleri ve 3B gölgeleme), uydu termal yüzey sıcaklığı (Landsat LST anomalisi + Sentinel-2 albedo/NDVI) ve hidrolojik yüzey akış modellerini **fizik-bilgili Açıklanabilir Yapay Zekâ (XAI)** karar motorunda birleştiren bir **mekânsal dijital ikiz platformudur**:

1. **Biyosolar Sinerji Fiziği:** Kuraklığa dayanıklı *Sedum* yeşil çatı katmanının bitkisel evapotranspirasyonla panel sıcaklığını **5–8 °C düşürerek sağladığı ekstra PV elektrik üretimini ($+\Delta\text{MWh/yıl}$)**, **tutulan yağmur suyu hacmini ($\text{m}^3/\text{yıl}$)** ve **bina HVAC yalıtım kazancını** eşzamanlı hesaplar.
2. **Zorunlu Mühendislik Güvenlik Kilitleri (Hard Guardrails):** Bina statik ek yük rezervini ($\ge 110\text{ kg/m}^2$ biyosolar, $\ge 25\text{ kg/m}^2$ hafif GES), eğim ve 3B gölge sınırlarını denetleyerek her binayı 4 sınıftan birine (*Biyosolar Hibrit, Standart Hafif GES, Ekstansif Yeşil Çatı, Uygun Değil*) atar.
3. **Bütçe Kısıtlı Portföy Optimizasyonu:** Kurumun belirlediği yatırım bütçesi (CAPEX) altında birim TL başına maksimum enerji, su ve karbon getirisi sağlayan çatı sepetini saniyeler içinde seçer.

> **Örnek / Sentetik Veri Bildirimi:** Bu depodaki `data/synthetic_campus_roofs.geojson` veri seti ve üretilen tüm metrikler **örnek/sentetik demo verisidir**; gerçek kişi veya kurum gizli verisi içermez. Sistem harici hiçbir API anahtarı veya internet bağlantısı gerektirmeden **%100 yerel/çevrimdışı (offline)** çalışır.

---

## 2. Örnek / Sentetik Kampüs Senaryosu Özeti (`25.000.000 TL` Bütçe)

| Gösterge | Sentetik Portföy Çıktısı | Açıklama |
| :--- | :--- | :--- |
| **İncelenen / Uygun Bina** | `14 Bina` / `12 Uygun` | 2 bina statik/eğim/gölge güvenlik kilidiyle elendi |
| **Bütçe Kullanımı (CAPEX)** | `24.686.520 TL` (`%98,7`) | 4 yüksek öncelikli çatı otomatik seçildi |
| **Yıllık Temiz Enerji + Yalıtım** | `703,5 MWh/yıl` | PV üretimi + bina soğutma/yalıtım eşdeğeri |
| **Biyosolar Soğutma Ek Kazancı** | `+20,7 MWh/yıl` (`+%5,4 – %5,8`) | Evapotranspirasyonla panel hücre sıcaklığı düşüşü farkı |
| **Tutulan Yağmur Suyu** | `2.998 m³/yıl` | Kanalizasyon/taşkın şebekesine binmeyen yağış hacmi |
| **Yıllık Karbon Azaltımı** | `321,4 tCO₂e/yıl` | Şebeke emisyon ikamesi + bitkisel karbon tutumu |

---

## 3. Dokümantasyon ve Başvuru Paketi

* [**Proje Seçim Matrisi (`docs/project_selection.md`)**](docs/project_selection.md) — 3 aday proje karşılaştırması, 100 puanlık değerlendirme ve seçim gerekçesi.
* [**Yarışma Proje Teklifi (`docs/proposal_tr.md`)**](docs/proposal_tr.md) — Resmî başvuru dokümanının 8 zorunlu başlığına uyumlu kapsamlı teknik ve ticari teklif.
* [**Sistem Mimarisi (`docs/architecture.md`)**](docs/architecture.md) — 4 katmanlı mimari diyagram, fiziksel denklemler, açık veri kaynakları, sınırlılıklar ve KVKK/güvenlik notları.
* [**Ekip Görev Dağılımı & Takvim (`docs/team_roles.md`)**](docs/team_roles.md) — Ayça, Aziz, Ömer ve Şuara için modül sahipliği ve teslim planı.
* [**3 Dakikalık Sunum & Demo Rehberi (`docs/pitch_and_demo.md`)**](docs/pitch_and_demo.md) — Saniye bazlı jüri sunum akışı, canlı demo adımları ve jüri soru-cevapları.

---

## 4. Klasör Yapısı

```text
biosolartwin/
├── README.md
├── docs/
│   ├── assets/dashboard_preview.svg
│   ├── project_selection.md
│   ├── proposal_tr.md
│   ├── architecture.md
│   ├── team_roles.md
│   └── pitch_and_demo.md
├── data/
│   └── synthetic_campus_roofs.geojson
├── outputs/
│   ├── scored_roofs.geojson
│   ├── priority_ranking.csv
│   └── summary_report.json
├── scripts/
│   ├── generate_dashboard_preview.py
│   └── generate_submission_docx.py
├── src/
│   ├── __init__.py
│   ├── models.py
│   ├── physics.py
│   ├── recommender.py
│   ├── cli.py
│   └── server.py
├── web/
│   ├── index.html
│   ├── styles.css
│   └── app.js
└── tests/
    └── test_engine.py
```

---

## 5. Hızlı Başlangıç (Sıfır Kurulum / Offline)

Proje **yalnızca Python 3 standart kütüphanesi** (`Python 3.10+`) ve saf HTML5/SVG/JS kullandığı için `pip install` veya harici API anahtarı gerektirmez.

```bash
# 1. Toplu analiz çalıştırma ve QGIS uyumlu GeoJSON / CSV üretimi
python -m src.cli --budget 25000000

# 2. İnteraktif 2.5B Dijital İkiz Web Arayüzünü başlatma (http://127.0.0.1:8000)
python -m src.server --port 8000

# 3. Otomatik birim ve HTTP uç nokta testlerini çalıştırma (9/9 test)
python -m unittest discover -s tests -v
```

*(Sunucu başlatmadan doğrudan `web/index.html` dosyasını tarayıcıda açarak da gömülü istemci motoru üzerinden çevrimdışı simülatörü deneyimleyebilirsiniz.)*
