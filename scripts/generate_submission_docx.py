"""Turkcell Yarının Teknoloji Liderleri resmî `basvuru-dokumani.docx` doldurucu.

Orijinal Turkcell Word şablonunun tüm tablo, kenarlık, Greycliff TR yazı tipi ve
açılır liste (<w:sdt>) yapısını koruyarak 8 zorunlu bölümü karakter limitlerini
(boşluklar dahil) tek tek doğrulayıp doldurur.
"""

from __future__ import annotations

import copy
import shutil
import zipfile
import xml.etree.ElementTree as ET
from pathlib import Path


W_NS = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
XML_NS = "http://www.w3.org/XML/1998/namespace"
NS = {"w": W_NS}

PROJECT_ROOT = Path(__file__).resolve().parent.parent
OUTPUT_DIR = PROJECT_ROOT / "submission"
TEMPLATE_COPY = OUTPUT_DIR / "orijinal_bos_sablon.docx"
DEFAULT_TEMPLATE = TEMPLATE_COPY
FILLED_DOCX = OUTPUT_DIR / "BioSolarTwin_Turkcell_Basvuru_Dokumani.docx"


# Üst bilgi tablosu alanları (Açılır menü değerleri şablondaki birebir değerlerdir)
HEADER_FIELDS = {
    "Projenizin başlığını buraya yazınız.": (
        "BioSolarTwin — 3B Mekânsal Dijital İkiz ve Açıklanabilir Yapay Zekâ "
        "Destekli Biyosolar Çatı Karar Destek Platformu"
    ),
    "Adınızı soyadınızı buraya yazınız.": (
        "Ayça İdil Özbek (Proje Sorumlusu), Aziz Er, Ömer Coşar"
    ),
}

SDT_SELECTIONS = [
    "Enerji, İklim ve Yeşil Teknolojiler",
    "Enerji ve Altyapı",
]


# 8 Zorunlu Bölüm: (Şablondaki yer tutucu başlangıç metni, Azami karakter limiti, Yanıt metni)
SECTIONS = [
    (
        "1. Ekip Yapısı ve Yetkinlikler",
        "[Ekip üyelerinizin rollerini",
        1200,
        (
            "İTÜ Geomatik Mühendisliği lisans öğrencilerinden oluşan ekibimiz; 3B mekânsal veri, "
            "uzaktan algılama, güneş enerjisi ve yazılım geliştirmede tamamlayıcı uzmanlığa sahiptir:\n"
            "• Ayça İdil Özbek (Proje Sorumlusu — Enerji, Uzaktan Algılama & Ürün Stratejisi): Sentinel-2/Landsat "
            "analizi, GES Academy güneş enerjisi eğitimi, SHGM İHA-1 pilot lisansı, Python/SQL ve iş geliştirme "
            "deneyimine sahiptir (Enerjisa & Womentum 2026 İnovasyon Yarışması kategori 2.'si).\n"
            "• Aziz Er (3B Fotogrametri & Nokta Bulutu): LiDAR/İHA nokta bulutundan DSM/DTM üretimi, 3B çatı "
            "eğim/bakı/engel (baca, parapet, HVAC) segmentasyonu ve güneş gölgeleme simülasyonunu yürütür.\n"
            "• Ömer Coşar (Mekânsal Veri Bilimi & AI): GeoJSON/PostGIS veri hattı, açıklanabilir çok kriterli "
            "karar motoru (XAI), bütçe optimizasyonu ve REST API/test altyapısını geliştirir.\n"
            "• Sude Şuara Karakuş (Görselleştirme & UX — Çapraz/Destek): 2.5B interaktif dijital ikiz arayüzü, "
            "kartografik tasarım ve teknik dokümantasyona katkı sağlar.\n"
            "Üyeler projeye haftalık 15-20 saat ayırmaktadır. İnşaat statik saha tahkiki için İTÜ akademik "
            "danışmanlığı alınmaktadır."
        ),
    ),
    (
        "2. Projenin Kısa Özeti",
        "[Projenizin çekirdek değer önerisini",
        1000,
        (
            "Kentsel ve endüstriyel çatılarda klasik güneş panelleri (GES), yazın 65-75 °C'ye ulaşan çatı "
            "sıcaklığı nedeniyle %10-18 ısıl verim kaybı yaşarken; geçirimsiz çatılar kentsel ısı adası (UHI) "
            "ve sağanaklarda taşkın yükünü büyütmektedir. Biyosolar çatı (yeşil çatı bitki örtüsü + PV panel), "
            "bitkisel evapotranspirasyon ile panel sıcaklığını 5-8 °C düşürerek elektrik üretimini artırır, "
            "yağmur suyunu tutar ve binayı yalıtır.\n"
            "BioSolarTwin; 3B fotogrametri/LiDAR çatı geometrisi, uydu termal yüzey sıcaklığı (LST) ve hidrolojik "
            "akış modellerini birleştiren açıklanabilir yapay zekâ (XAI) destekli bir dijital ikiz platformudur. "
            "Kampüs, belediye, OSB ve veri merkezi binalarını sahaya çıkmadan analiz ederek her çatı için "
            "Biyosolar Hibrit, Standart GES, Yeşil Çatı veya Uygun Değil kararını üretir; bütçe kısıtı altında "
            "maksimum enerji, su ve karbon getirili yatırım portföyünü optimize eder. Yerel/offline çalışan MVP "
            "prototipi tamamlanmıştır."
        ),
    ),
    (
        "3. Problem, İhtiyaç ve Hedef Kullanıcı",
        "[Problemin tanımını",
        1800,
        (
            "Kurumsal kampüsler, Organize Sanayi Bölgeleri (OSB), veri merkezleri ve belediyeler Net-Sıfır "
            "hedefleri için çatı GES yatırımlarını hızlandırmaktadır. Ancak mevcut planlamada üç kritik problem "
            "çözümsüz kalmaktadır:\n"
            "1) Isıl Verim Kaybı: Kristal silisyum PV paneller 25 °C (STC) üzerinde her 1 °C hücre sıcaklığı "
            "artışında ~%0,40 güç kaybeder. Koyu renkli beton/membran çatılarda yazın oluşan sıcak mikro-iklim, "
            "potansiyel elektrik üretiminin önemli bölümünü silmektedir.\n"
            "2) Kentsel Isı Adası ve Taşkın Yükü: Yoğun yapılaşmış alanlarda çatı yüzeyleri ısı adasını "
            "şiddetlendirerek bina soğutma faturasını artırmakta; %85-90 yüzey akış katsayısına sahip geçirimsiz "
            "çatılar ani yağışlarda altyapı taşkın piklerini büyütmektedir.\n"
            "3) 2B Körlük ve Yanlış Çatı Seçimi: Mevcut güneş haritaları çatıları düz 2B poligon saymakta; 3B "
            "parapet/HVAC gölgelerini, bina statik yük sınırını (kg/m²) ve yeşil çatı-PV soğutma sinerjisini "
            "birlikte hesaplayamamaktadır.\n"
            "Kullanıcı ve Müşteri Ayrımı: Sistemin günlük kullanıcıları enerji/tesis yöneticileri, belediye "
            "iklim/CBS uzmanları ve GES EPC mühendisleridir. Ödeme yapan müşteriler (B2B/B2G) ise veri merkezi "
            "ve plaza işletmecileri (başta Turkcell), OSB yönetimleri, belediyeler ve üniversite kampüsleridir.\n"
            "Mevcut Alternatifler: PVGIS, Google Solar veya tekil bina çizim araçları (HelioScope vb.) yalnızca "
            "standart PV ışınımına odaklanır; biyosolar evapotranspirasyon soğutma kazancını, yağmur suyu "
            "tutumunu ve binlerce bina arasında bütçe kısıtlı çok-amaçlı portföy seçimini yapamaz."
        ),
    ),
    (
        "4. Çözüm, Sağladığı Değer ve Özgünlük",
        "[Çözümünüzü, en önemli 3 özgün yönünü",
        2200,
        (
            "BioSolarTwin, çok katmanlı 3B geomatik ve termal uydu verisini fizik-bilgili açıklanabilir karar "
            "motoruyla birleştiren web tabanlı bir karar destek platformudur. Kullanıcı kampüs/ilçe sınırını ve "
            "yatırım bütçesini girdiğinde sistem tüm çatıları dijital ikiz olarak simüle eder ve saniyeler içinde "
            "bina bazlı yatırım reçetesini sunar.\n"
            "En Önemli 3 Özgün Özellik:\n"
            "1) Fizik-Bilgili Biyosolar Sinerji Motoru: Standart çatı ile kuraklığa dayanıklı Sedum tabanlı "
            "biyosolar çatı arasındaki PV hücre sıcaklığı farkını (ΔT), buna bağlı ekstra elektrik üretimini "
            "(+ΔMWh/yıl), tutulan yağmur suyu hacmini (m³/yıl), bina HVAC yalıtım tasarrufunu ve 20 yıllık "
            "NPV'yi eşzamanlı çözer.\n"
            "2) 3B Engel/Gölge ve Zorunlu Statik Güvenlik Kilidi: Nokta bulutu/DSM türevli eğim, bakı, net alan "
            "ve 3B gölgeleme kaybını; suya doygun yeşil çatı+panel statik yük eşiği (>=110 kg/m² biyosolar, "
            ">=25 kg/m² hafif GES) ile birlikte denetleyerek yapısal açıdan riskli binaları otomatik eler veya "
            "hafif GES'e yönlendirir.\n"
            "3) Açıklanabilir Yapay Zekâ (XAI) ve Portföy Optimizasyonu: Kara kutu tahmin yerine her bina "
            "kararının % kaçının güneş sinerjisi, termal ısı adası aciliyeti, taşkın azaltımı ve finansal "
            "ROI'den geldiğini şeffafça açıklar; sabit CAPEX bütçesiyle maksimum etki sağlayan çatı sepetini seçer.\n"
            "Taklit Edilebilirlik Engeli ve Patent Potansiyeli: Uydu termal anomalisi (LST) ve Sentinel-2 "
            "albedo/NDVI katmanlarını 3B fotogrametrik gölgeleme matrisiyle birleştirip mikro-iklim soğutmalı "
            "PV verim denklemini çözen mekânsal füzyon yöntemi ile kurulum sonrasında Turkcell NB-IoT çatı "
            "sıcaklık/nem sensörlerinden gelen canlı telemetriyle kendi katsayılarını kalibre eden kapalı-çevrim "
            "dijital ikiz mimarisi yerli yöntem/yazılım patenti potansiyeli taşımaktadır."
        ),
    ),
    (
        "5. Ürün Yapısı, Teknik Altyapı ve Uygulanabilirlik",
        "[Mimari bileşenleri",
        3000,
        (
            "Sistem 4 modüler katmandan oluşur:\n"
            "1) Veri Girdi Katmanı: İHA fotogrametrisi/LiDAR nokta bulutu türevli DSM-DTM (çatı eğimi, bakı, "
            "engel oranı, 3B gölgeleme faktörü), bina poligonları (GeoJSON/PostGIS), Sentinel-2 MSI (10 m NDVI "
            "ve yüzey albedosu), Landsat 8/9 TIRS (Yüzey Sıcaklığı / LST ısı adası anomalisi), bölgesel ışınım "
            "(GHI) ve yağış normalleri.\n"
            "2) Fiziksel Simülasyon Katmanı (Python - src/physics.py): Eğim/azimut ışınım transpozisyonu, NOCT "
            "tabanlı standart ve biyosolar PV hücre sıcaklığı hesabı, γ=-0,0040/°C ısıl güç düzeltmesi, yüzey "
            "akış katsayısı düşüşüyle (C=0,88 -> 0,32) tutulan yağmur suyu hacmi, HVAC yalıtım kazancı, tCO₂e "
            "azaltımı ve 20 yıllık indirgenmiş nakit akışı (NPV) modellerini çalıştırır.\n"
            "3) Açıklanabilir AI Karar & Optimizasyon Katmanı (src/recommender.py): Dört kriterli normalize "
            "skorlama (%35 Güneş/Sinerji, %25 Termal UHI, %20 Taşkın, %20 Finansal Verim) ile XAI faktör katkı "
            "yüzdelerini üretir ve bütçe kısıtlı kesikli portföy optimizasyonunu çözer.\n"
            "• İnsan Kontrolü ve Hatalı Çıktı Yönetimi: Model skoru yüksek çıksa dahi statik rezerv (<25 veya "
            "<110 kg/m²), aşırı eğim (>35°) veya yüksek 3B gölge (>%48) sınırlarında kural tabanlı Güvenlik "
            "Kilidi (Hard Guardrail) devreye girer; nihai uygulama öncesi inşaat mühendisi yerinde statik "
            "tahkik uyarısı zorunlu tutulur.\n"
            "4) Sunum, API ve CBS Çıktı Katmanı (src/server.py, src/cli.py, web/): Harici API anahtarı veya "
            "internet gerektirmeden çalışan yerel REST API (/api/roofs, /api/optimize), QGIS/ArcGIS uyumlu "
            "scored_roofs.geojson + CSV üreten CLI ve interaktif 2.5B izometrik Web Karar Destek Arayüzü.\n"
            "Veri Güvenliği, KVKK ve Ölçeklenebilirlik: Sistem yalnızca fiziksel bina çatısı geometrisi ve "
            "çevresel uydu verisi işler; hiçbir kişisel veri (PII) tutmaz ve KVKK ile tam uyumludur. İHA "
            "çekimlerinde sokak/cephe verileri kırpılarak yalnızca çatı düzlemleri işlenir. PostGIS R-Tree/GiST "
            "uzamsal indeksleme ve Turkcell Egemen Bulut üzerinde ilçe/il ölçeğinde yüz binlerce binaya yatay "
            "ölçeklenebilir.\n"
            "Açık Kaynak Kod Deposu ve Mimari Dokümantasyon:\n"
            "• GitHub Repo (Çalışan MVP, Sentetik Veri, CI Testleri ve Mimari Şemalar): "
            "https://github.com/aycidil/biosolartwin"
        ),
    ),
    (
        "6. Pazar Potansiyeli, Rekabet ve İş Modeli",
        "[Pazar büyüklüğünüzü",
        2400,
        (
            "Hedef Sektör ve Pazar Büyüklüğü (TAM / SAM / SOM):\n"
            "• TAM (Küresel Kentsel GES, Yeşil Altyapı Dijital İkiz ve Akıllı Bina Analitiği Pazarı): Küresel "
            "ölçekte hızla büyüyen kentsel karbonsuzlaşma, çatı GES planlama ve iklim uyumu yazılım pazarı.\n"
            "• SAM (Türkiye Kurumsal, Endüstriyel ve Kamusal Çatı Pazarı): Türkiye genelindeki 400+ Organize "
            "Sanayi Bölgesi (OSB), 81 il ve büyükşehir belediyeleri, 200+ üniversite kampüsü, veri merkezleri, "
            "hastaneler ve lojistik tesisler.\n"
            "• SOM (İlk 24 Ay Hedef Pazar): İstanbul ve Marmara Bölgesi'ndeki büyükşehir/ilçe belediyeleri, "
            "Yeşil OSB dönüşüm programındaki ilk 25 sanayi bölgesi, üniversite kampüsleri ve Turkcell Veri "
            "Merkezleri / Teknoloji Plazaları.\n"
            "Rekabet Analizi ve Üstünlük: Yabancı güneş tasarım yazılımları (Aurora Solar, HelioScope) tekil "
            "çatı panel dizilimine odaklanır; kentsel ısı adası termal kaybını, biyosolar soğutma sinerjisini ve "
            "yağmur suyu taşkın tutumunu hesaplamaz. Klasik mühendislik danışmanlığı ise bina başına yüksek "
            "saha keşif maliyeti ve aylar süren manuel raporlama gerektirir. BioSolarTwin; Enerji + Su + İklim + "
            "Finans optimizasyonunu portföy ölçeğinde dakikalar içinde yapan ilk yerel dijital ikizdir.\n"
            "Gelir Modeli ve Turkcell Sinerjisi:\n"
            "1) İç Pilot Değer: Turkcell kendi veri merkezleri ve şebeke santral binalarında hem soğutma yükünü "
            "azaltıp hem çatı GES verimini artırmak için ilk kullanıcı olur.\n"
            "2) B2B/B2G Bulut SaaS Lisansı: Belediye, OSB ve kurumsal tesislere analiz edilen çatı alanı/bina "
            "sayısı bazlı yıllık abonelik (Turkcell Dijital İş Servisleri kanalıyla).\n"
            "3) Turkcell NB-IoT Doğrulama Paketi: Kurulum yapılan çatılarda toprak nemi ve panel altı "
            "sıcaklığını izleyen düşük güçlü NB-IoT sensör paketiyle tekrarlayan telemetri ve ESG raporlama geliri."
        ),
    ),
    (
        "7. Mevcut Gelişim Durumu, Testler ve Başarı Kriterleri",
        "[MVP/prototip aşamanızı",
        2000,
        (
            "Mevcut Prototip (MVP) Durumu: Projenin harici API anahtarı gerektirmeden yerel/offline çalışan uçtan "
            "uca MVP prototipi tamamlanmış ve GitHub üzerinde (GitHub Actions CI otomatik testleriyle) yayına "
            "alınmıştır. Tamamlanan modüller: 14 farklı bina tipolojisini (veri merkezi, fakülte, Ar-Ge plazası, "
            "hafif çelik depo, gölgeli blok, tarihi kâgir yapı vb.) içeren örnek/sentetik 3B GeoJSON veri seti; "
            "fiziksel PV-biyosolar soğutma ve hidroloji motoru; statik güvenlik kilitli XAI karar ve bütçe "
            "optimizasyon motoru; QGIS uyumlu CLI; yerel REST API ve 2.5B interaktif web simülatörü.\n"
            "Gerçekleştirilen Teknik Testler ve Örnek/Sentetik Doğrulama Sonuçları:\n"
            "• 9 adet otomatik birim ve uçtan uca HTTP API testi (%100 başarılı) ile fizik denklemleri, bütçe "
            "sınırları ve statik güvenlik kilitleri doğrulanmıştır.\n"
            "• 14 binalık örnek/sentetik kampüs senaryosunda: Uygun betonarme çatılarda biyosolar hibrit sistem, "
            "yaz pik PV hücre sıcaklığını 6,5-7,6 °C düşürerek yıllık elektrik üretiminde +%5,2 ila +%6,1 ek "
            "soğutma kazancı sağlamış; 25 Milyon TL örnek bütçe altında seçilen portföyde yılda 703,5 MWh enerji "
            "(+20,7 MWh biyosolar soğutma farkı), 2.998 m³ yağmur suyu tutumu ve 321,4 tCO₂e karbon azaltımı "
            "hesaplanmıştır (sentetik demo çıktısı). Statik rezervi düşük (55 kg/m²) çelik depo ise güvenlik "
            "kilidiyle otomatik olarak hafif Standart GES'e yönlendirilmiştir.\n"
            "Başarı Kriterleri (KPI): 3B çatı/engel segmentasyonunda IoU >= %88; saha biyosolar üretim "
            "verisiyle MAPE <= %8 hata payı; 1.000 binalık ilçe portföy analiz süresinin < 15 saniye olması ve "
            "ön fizibilite keşif maliyetinde %60+ tasarruf."
        ),
    ),
    (
        "8. Yol Haritası ve Risk Yönetimi",
        "[İş paketlerini",
        1500,
        (
            "Yol Haritası ve Kilometre Taşları:\n"
            "• Faz 1 (Aralık 2026 - Ocak 2027 | TRL-4 MVP - Tamamlandı): Fizik-bilgili biyosolar motoru, XAI "
            "bütçe optimizasyonu, 2.5B offline web arayüzü ve sentetik kampüs doğrulaması (Tüm ekip).\n"
            "• Faz 2 (Şubat - Mart 2027 | TRL-5 Saha Kalibrasyonu): İTÜ Ayazağa Kampüsü'nde seçilecek örnek "
            "binalar için gerçek İHA fotogrametrik 3B DSM üretimi (Aziz), Sentinel-2/Landsat LST zaman serisi "
            "kalibrasyonu (Ayça) ve PostGIS 1.000+ bina hız testi (Ömer).\n"
            "• Faz 3 (Nisan - Mayıs 2027 | TRL-6 Pilot & Final): Örnek bir Turkcell Veri Merkezi / Santral "
            "Binası çatısı dijital ikiz vaka analizi, prototip NB-IoT sıcaklık/nem sensör kalibrasyonu ve "
            "kurumsal SaaS arayüz cilası (Şuara & Tüm Ekip).\n"
            "Risk Yönetimi ve Önlemler:\n"
            "• Statik Yük Riski: Eski çatılarda aşırı yük riskine karşı zorunlu 110 kg/m² güvenlik kilidi ve "
            "uygulama öncesi inşaat mühendisi statik onayı şartı.\n"
            "• Uydu Termal Çözünürlük Sınırı: Landsat TIRS piksellerinin Sentinel-2 10 m NDVI/albedo ile "
            "keskinleştirilmesi ve öncelikli tesislerde İHA termal/RGB tarama.\n"
            "• Yaz Kuraklığı & Yüksek İlk CAPEX: Susuzluğa dayanıklı Sedum türleri + tutulan yağmur suyundan "
            "damla nemlendirme; bütçe optimizasyonuyla biyosoların yalnızca ROI'si en yüksek çatılara önerilmesi."
        ),
    ),
]


def _make_clean_run(text: str) -> ET.Element:
    """Turkcell şablonunun Greycliff TR fontunu koruyan koyu renkli, düz (italik olmayan) metin çalışması."""
    r = ET.Element(f"{{{W_NS}}}r")
    r_pr = ET.SubElement(r, f"{{{W_NS}}}rPr")
    r_fonts = ET.SubElement(r_pr, f"{{{W_NS}}}rFonts")
    r_fonts.set(f"{{{W_NS}}}ascii", "Greycliff TR")
    r_fonts.set(f"{{{W_NS}}}hAnsi", "Greycliff TR")
    r_fonts.set(f"{{{W_NS}}}cstheme", "majorHAnsi")
    color = ET.SubElement(r_pr, f"{{{W_NS}}}color")
    color.set(f"{{{W_NS}}}val", "0F172A")
    sz = ET.SubElement(r_pr, f"{{{W_NS}}}sz")
    sz.set(f"{{{W_NS}}}val", "20")  # 10 pt okunaklı gövde boyutu

    lines = text.split("\n")
    for idx, line in enumerate(lines):
        if idx > 0:
            ET.SubElement(r, f"{{{W_NS}}}br")
        t = ET.SubElement(r, f"{{{W_NS}}}t")
        t.set(f"{{{XML_NS}}}space", "preserve")
        t.text = line
    return r


def _replace_paragraph_runs(p_elem: ET.Element, new_text: str) -> None:
    p_pr = p_elem.find(f"{{{W_NS}}}pPr")
    for child in list(p_elem):
        if child is not p_pr:
            p_elem.remove(child)
    p_elem.append(_make_clean_run(new_text))


def generate_filled_docx(template_path: Path = DEFAULT_TEMPLATE, output_path: Path = FILLED_DOCX) -> None:
    if not template_path.exists():
        raise FileNotFoundError(f"Şablon bulunamadı: {template_path}")

    # Önce tüm karakter limitlerini kesin olarak doğrula
    print("=" * 84)
    print(" TURKCELL RESMÎ BAŞVURU DOKÜMANI KARAKTER LİMİTİ DOĞRULAMASI (BOŞLUKLAR DAHİL)")
    print("=" * 84)
    for title, _prefix, limit, content in SECTIONS:
        char_len = len(content)
        remaining = limit - char_len
        if char_len > limit:
            raise ValueError(f"KARAKTER AŞIMI! {title}: {char_len} > {limit}")
        print(f" [OK] {title:<54} : {char_len:>4} / {limit:<4} (Kalan: {remaining:>3})")
    print("=" * 84)

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    if not TEMPLATE_COPY.exists():
        shutil.copy2(template_path, TEMPLATE_COPY)

    with zipfile.ZipFile(template_path, "r") as zin:
        xml_bytes = zin.read("word/document.xml")
        other_Entries = {name: zin.read(name) for name in zin.namelist() if name != "word/document.xml"}

    ET.register_namespace("w", W_NS)
    root = ET.fromstring(xml_bytes)

    # 1. İki adet açılır liste (<w:sdt>) seçimini güncelle
    sdts = root.findall(".//w:sdt", NS)
    if len(sdts) != len(SDT_SELECTIONS):
        raise RuntimeError(f"Beklenen 2 SDT kontrolü yerine {len(sdts)} bulundu.")

    for sdt, selected_val in zip(sdts, SDT_SELECTIONS):
        sdt_pr = sdt.find("w:sdtPr", NS)
        if sdt_pr is not None:
            plc = sdt_pr.find("w:showingPlcHdr", NS)
            if plc is not None:
                sdt_pr.remove(plc)
        sdt_content = sdt.find("w:sdtContent", NS)
        if sdt_content is not None:
            p = sdt_content.find(".//w:p", NS)
            if p is not None:
                _replace_paragraph_runs(p, selected_val)

    # 2. Üst bilgi ve 8 bölüm yer tutucu paragraflarını doldur
    replaced_headers = 0
    replaced_sections = set()

    for p in root.findall(".//w:p", NS):
        full_text = "".join(p.itertext()).strip()
        if not full_text:
            continue

        if full_text in HEADER_FIELDS:
            _replace_paragraph_runs(p, HEADER_FIELDS[full_text])
            replaced_headers += 1
            continue

        for title, prefix, _limit, content in SECTIONS:
            if full_text.startswith(prefix):
                _replace_paragraph_runs(p, content)
                replaced_sections.add(title)
                break

    if replaced_headers != len(HEADER_FIELDS):
        raise RuntimeError(f"Üst bilgi alanlarından bazıları eşleşmedi ({replaced_headers}/{len(HEADER_FIELDS)}).")
    if len(replaced_sections) != len(SECTIONS):
        missing = {s[0] for s in SECTIONS} - replaced_sections
        raise RuntimeError(f"Eşleşmeyen bölümler var: {missing}")

    updated_xml = ET.tostring(root, encoding="utf-8", xml_declaration=True)
    with zipfile.ZipFile(output_path, "w", compression=zipfile.ZIP_DEFLATED) as zout:
        for name, data in other_Entries.items():
            zout.writestr(name, data)
        zout.writestr("word/document.xml", updated_xml)

    print(f"Doldurulmuş resmî DOCX hazır: {output_path}")


if __name__ == "__main__":
    generate_filled_docx()
