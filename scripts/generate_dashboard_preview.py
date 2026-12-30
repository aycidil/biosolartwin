"""BioSolarTwin 2.5B Karar Destek Arayüzünün gerçek simülasyon verisinden SVG önizlemesini üretir."""

from __future__ import annotations

import json
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parent.parent
REPORT_PATH = PROJECT_ROOT / "outputs" / "summary_report.json"
GEOJSON_PATH = PROJECT_ROOT / "data" / "synthetic_campus_roofs.geojson"
OUT_SVG = PROJECT_ROOT / "docs" / "assets" / "dashboard_preview.svg"

COLORS = {
    "BIOSOLAR_HYBRID": ("#10b981", "#065f46"),
    "STANDARD_PV": ("#f59e0b", "#92400e"),
    "EXTENSIVE_GREEN_ROOF": ("#06b6d4", "#155e75"),
    "NOT_SUITABLE": ("#475569", "#1e293b"),
}


def project(lon: float, lat: float) -> tuple[float, float]:
    min_lon, max_lon = 29.0170, 29.0271
    min_lat, max_lat = 41.1033, 41.1080
    nx = (lon - min_lon) / (max_lon - min_lon)
    ny = (max_lat - lat) / (max_lat - min_lat)
    x = 55 + nx * 645 - ny * 28
    y = 195 + ny * 320
    return (round(x, 1), round(y, 1))


def main() -> None:
    report = json.loads(REPORT_PATH.read_text(encoding="utf-8"))
    geo = json.loads(GEOJSON_PATH.read_text(encoding="utf-8"))
    geom_by_id = {
        f["properties"]["building_id"]: f["geometry"]["coordinates"][0][:4]
        for f in geo["features"]
    }

    port = report["portfolio"]
    bldgs = report["buildings"]
    selected_ids = set(port["selected_building_ids"])
    top = bldgs[0]  # SYN-BLD-01

    sorted_draw = sorted(
        bldgs,
        key=lambda b: geom_by_id[b["building_id"]][0][1],
        reverse=True,
    )

    polys_svg = []
    for b in sorted_draw:
        bid = b["building_id"]
        ring = geom_by_id[bid]
        base = [project(lon, lat) for lon, lat in ring]
        ext = round(b["height_m"] * 0.85, 1)
        roof = [(x, round(y - ext, 1)) for x, y in base]
        fill, wall = COLORS[b["recommended_class"]]
        in_p = bid in selected_ids
        is_sel = bid == top["building_id"]

        sw = " ".join(f"{x},{y}" for x, y in [roof[3], roof[2], base[2], base[3]])
        ew = " ".join(f"{x},{y}" for x, y in [roof[1], roof[2], base[2], base[1]])
        rf = " ".join(f"{x},{y}" for x, y in roof)
        cx = round((roof[0][0] + roof[2][0]) / 2, 1)
        cy = round((roof[0][1] + roof[2][1]) / 2, 1)

        stroke = "#ffffff" if is_sel else ("#ffc900" if in_p else "#09111f")
        sw_w = "2.8" if is_sel else ("2.0" if in_p else "1.0")
        op = "1.0" if (in_p or is_sel or b["recommended_class"] == "NOT_SUITABLE") else "0.75"

        polys_svg.append(f'<g opacity="{op}">')
        polys_svg.append(f'  <polygon points="{sw}" fill="{wall}" stroke="#09111f" stroke-width="0.7"/>')
        polys_svg.append(f'  <polygon points="{ew}" fill="{wall}" opacity="0.85" stroke="#09111f" stroke-width="0.7"/>')
        polys_svg.append(f'  <polygon points="{rf}" fill="{fill}" stroke="{stroke}" stroke-width="{sw_w}"/>')
        if b["recommended_class"] in ("BIOSOLAR_HYBRID", "STANDARD_PV"):
            polys_svg.append(f'  <polygon points="{rf}" fill="url(#hatch)"/>')
        short_id = bid.replace("SYN-", "")
        polys_svg.append(
            f'  <text x="{cx}" y="{cy - 1}" text-anchor="middle" font-family="Segoe UI, Arial, sans-serif" '
            f'font-size="10" font-weight="800" fill="#04101d">{short_id}</text>'
        )
        polys_svg.append(
            f'  <text x="{cx}" y="{cy + 10}" text-anchor="middle" font-family="Segoe UI, Arial, sans-serif" '
            f'font-size="9" font-weight="700" fill="#04101d">{b["priority_score"]:.0f}p</text>'
        )
        polys_svg.append("</g>")

    xai = top["xai_contributions_pct"]
    OUT_SVG.parent.mkdir(parents=True, exist_ok=True)

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 620" width="1200" height="620">
  <defs>
    <linearGradient id="bgGrad" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#0d1b32"/>
      <stop offset="100%" stop-color="#08101e"/>
    </linearGradient>
    <linearGradient id="logoGrad" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#10b981"/>
      <stop offset="100%" stop-color="#0284c7"/>
    </linearGradient>
    <pattern id="grid" width="32" height="32" patternUnits="userSpaceOnUse">
      <path d="M 32 0 L 0 0 0 32" fill="none" stroke="#162947" stroke-width="1"/>
    </pattern>
    <pattern id="hatch" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(25)">
      <line x1="0" y1="0" x2="0" y2="8" stroke="rgba(255,255,255,0.26)" stroke-width="2"/>
    </pattern>
  </defs>

  <rect width="1200" height="620" rx="14" fill="url(#bgGrad)"/>

  <!-- Top Synthetic Notice & Header -->
  <rect x="0" y="0" width="1200" height="28" rx="14" fill="#172a4a"/>
  <rect x="0" y="14" width="1200" height="14" fill="#172a4a"/>
  <rect x="18" y="5" width="112" height="18" rx="9" fill="#ffc900"/>
  <text x="74" y="18" text-anchor="middle" font-family="Segoe UI, Arial, sans-serif" font-size="10" font-weight="800" fill="#09111f">ÇEVRİMDIŞI DEMO</text>
  <text x="142" y="18" font-family="Segoe UI, Arial, sans-serif" font-size="11" fill="#dbeafe">ÖRNEK / SENTETİK VERİ SETİ — 14 Binalık 3B Kampüs Dijital İkiz Simülasyonu (Bütçe: 25,0 Milyon TL)</text>

  <rect x="20" y="40" width="40" height="40" rx="10" fill="url(#logoGrad)"/>
  <text x="40" y="65" text-anchor="middle" font-family="Segoe UI, Arial, sans-serif" font-size="14" font-weight="800" fill="#04131d">BST</text>
  <text x="72" y="58" font-family="Segoe UI, Arial, sans-serif" font-size="18" font-weight="700" fill="#eef4ff">BioSolarTwin</text>
  <text x="192" y="58" font-family="Segoe UI, Arial, sans-serif" font-size="14" font-weight="600" fill="#ffc900">3B Biyosolar Çatı Dijital İkizi &amp; XAI Karar Motoru</text>
  <text x="72" y="76" font-family="Segoe UI, Arial, sans-serif" font-size="11" fill="#9ab0d1">İTÜ Geomatik Mühendisliği • 3B Fotogrametri/LiDAR + Sentinel-2/Landsat LST + Açıklanabilir Portföy Optimizasyonu</text>

  <!-- 5 KPI Cards -->
  <g transform="translate(20, 92)" font-family="Segoe UI, Arial, sans-serif">
    <rect x="0" y="0" width="222" height="62" rx="10" fill="#101d33" stroke="#243b61"/>
    <text x="14" y="19" font-size="10.5" fill="#9ab0d1">Seçilen Portföy Yatırımı (CAPEX)</text>
    <text x="14" y="41" font-size="18" font-weight="700" fill="#eef4ff">24,69 M TL</text>
    <text x="14" y="55" font-size="10" fill="#9ab0d1">{port["selected_count"]} / {port["candidate_count"]} uygun bina (%{port["budget_utilization_pct"]} bütçe)</text>

    <rect x="234" y="0" width="222" height="62" rx="10" fill="#101d33" stroke="#243b61"/>
    <text x="248" y="19" font-size="10.5" fill="#9ab0d1">Toplam Temiz Enerji + Yalıtım</text>
    <text x="248" y="41" font-size="18" font-weight="700" fill="#fbbf24">{port["total_annual_energy_mwh"]:.1f} MWh/yıl</text>
    <text x="248" y="55" font-size="10" fill="#9ab0d1">Yıllık şebeke elektrik + HVAC kazancı</text>

    <rect x="468" y="0" width="222" height="62" rx="10" fill="#101d33" stroke="#243b61"/>
    <text x="482" y="19" font-size="10.5" fill="#9ab0d1">Biyosolar Soğutma Ek Kazancı</text>
    <text x="482" y="41" font-size="18" font-weight="700" fill="#34d399">+{port["total_biosolar_cooling_gain_mwh"]:.1f} MWh/yıl</text>
    <text x="482" y="55" font-size="10" fill="#9ab0d1">Evapotranspirasyon panel soğutma farkı</text>

    <rect x="702" y="0" width="222" height="62" rx="10" fill="#101d33" stroke="#243b61"/>
    <text x="716" y="19" font-size="10.5" fill="#9ab0d1">Tutulan Yağmur Suyu (Taşkın)</text>
    <text x="716" y="41" font-size="18" font-weight="700" fill="#22d3ee">{port["total_stormwater_retained_m3"]:.0f} m³/yıl</text>
    <text x="716" y="55" font-size="10" fill="#9ab0d1">Altyapıya binmeyen yüzey akışı</text>

    <rect x="936" y="0" width="224" height="62" rx="10" fill="#101d33" stroke="#243b61"/>
    <text x="950" y="19" font-size="10.5" fill="#9ab0d1">Karbon Azaltımı &amp; Amortisman</text>
    <text x="950" y="41" font-size="18" font-weight="700" fill="#a3e635">{port["total_co2_abated_tons"]:.1f} tCO₂e/yıl</text>
    <text x="950" y="55" font-size="10" fill="#9ab0d1">Ağırlıklı geri dönüş: {port["weighted_payback_years"]:.1f} yıl</text>
  </g>

  <!-- Left 2.5D Map Panel -->
  <rect x="20" y="166" width="730" height="436" rx="12" fill="#101d33" stroke="#243b61"/>
  <text x="36" y="190" font-family="Segoe UI, Arial, sans-serif" font-size="13.5" font-weight="700" fill="#eef4ff">2.5B Kampüs Çatı Dijital İkiz Haritası (Sentetik 14 Bina)</text>

  <!-- Legend -->
  <g transform="translate(360, 179)" font-family="Segoe UI, Arial, sans-serif" font-size="10.5" fill="#9ab0d1">
    <rect x="0" y="0" width="10" height="10" rx="2" fill="#10b981"/><text x="14" y="9">Biyosolar Hibrit</text>
    <rect x="102" y="0" width="10" height="10" rx="2" fill="#f59e0b"/><text x="116" y="9">Standart GES</text>
    <rect x="196" y="0" width="10" height="10" rx="2" fill="#06b6d4"/><text x="210" y="9">Yeşil Çatı</text>
    <rect x="272" y="0" width="10" height="10" rx="2" fill="#475569"/><text x="286" y="9">Uygun Değil</text>
  </g>

  <g transform="translate(28, 200)">
    <rect x="0" y="0" width="714" height="390" rx="10" fill="#0b1628" stroke="#1e3356"/>
    <rect x="0" y="0" width="714" height="390" rx="10" fill="url(#grid)"/>
    <path d="M 18 195 Q 355 182 698 200" stroke="#1c3254" stroke-width="14" fill="none"/>
    <path d="M 272 12 L 248 378" stroke="#1c3254" stroke-width="11" fill="none"/>
  </g>

  <!-- Extruded 2.5D Buildings -->
  <g transform="translate(20, 42)">
    {"".join(polys_svg)}
  </g>

  <!-- Right Inspector Panel -->
  <rect x="764" y="166" width="416" height="436" rx="12" fill="#101d33" stroke="#243b61"/>
  <g transform="translate(780, 184)" font-family="Segoe UI, Arial, sans-serif">
    <text x="0" y="10" font-size="10.5" font-weight="700" fill="#ffc900">{top["building_id"]} • PORTFÖYDE SEÇİLİ (#1)</text>
    <text x="0" y="30" font-size="14.5" font-weight="700" fill="#eef4ff">{top["name"]}</text>
    <rect x="324" y="4" width="60" height="30" rx="8" fill="#1d355d" stroke="#355a96"/>
    <text x="354" y="24" text-anchor="middle" font-size="14" font-weight="800" fill="#ffc900">{top["priority_score"]:.1f}</text>

    <rect x="0" y="42" width="236" height="24" rx="12" fill="rgba(16,185,129,0.18)" stroke="#10b981"/>
    <text x="118" y="58" text-anchor="middle" font-size="11" font-weight="700" fill="#34d399">Biyosolar Hibrit (Yeşil Çatı + GES)</text>

    <!-- Telemetry Mini Grid -->
    <rect x="0" y="76" width="122" height="44" rx="7" fill="#162642"/>
    <text x="8" y="92" font-size="9.5" fill="#9ab0d1">Brüt / PV Alanı</text>
    <text x="8" y="110" font-size="11.5" font-weight="700" fill="#eef4ff">{top["gross_roof_area_m2"]:.0f} / {top["usable_pv_area_m2"]:.0f} m²</text>

    <rect x="131" y="76" width="122" height="44" rx="7" fill="#162642"/>
    <text x="139" y="92" font-size="9.5" fill="#9ab0d1">Statik Yük Rezervi</text>
    <text x="139" y="110" font-size="11.5" font-weight="700" fill="#34d399">{top["structural_reserve_kg_m2"]:.0f} kg/m² (Uygun)</text>

    <rect x="262" y="76" width="122" height="44" rx="7" fill="#162642"/>
    <text x="270" y="92" font-size="9.5" fill="#9ab0d1">LST Isı Anomalisi</text>
    <text x="270" y="110" font-size="11.5" font-weight="700" fill="#fbbf24">+{top["lst_uhi_anomaly_c"]:.1f} °C (Yüksek)</text>

    <!-- Comparison Box -->
    <rect x="0" y="130" width="384" height="126" rx="9" fill="#162642" stroke="#203658"/>
    <text x="12" y="149" font-size="11.5" font-weight="700" fill="#dbeafe">Standart GES vs. Biyosolar Fiziksel Karşılaştırma</text>

    <text x="12" y="168" font-size="10" fill="#9ab0d1">Yaz Pik PV Hücre Sıcaklığı (-{top["biosolar_temp_drop_c"]:.1f} °C soğutma)</text>
    <text x="12" y="184" font-size="10" fill="#cbd5e1">Standart</text>
    <rect x="68" y="175" width="242" height="9" rx="4" fill="#0b1628"/>
    <rect x="68" y="175" width="208" height="9" rx="4" fill="#f97316"/>
    <text x="318" y="184" font-size="10" font-weight="700" fill="#eef4ff">{top["cell_temp_std_c"]:.1f} °C</text>

    <text x="12" y="199" font-size="10" fill="#cbd5e1">Biyosolar</text>
    <rect x="68" y="190" width="242" height="9" rx="4" fill="#0b1628"/>
    <rect x="68" y="190" width="181" height="9" rx="4" fill="#10b981"/>
    <text x="318" y="199" font-size="10" font-weight="700" fill="#34d399">{top["cell_temp_bio_c"]:.1f} °C</text>

    <text x="12" y="219" font-size="10" fill="#9ab0d1">Yıllık PV Elektrik Üretimi (+%{top["biosolar_cooling_gain_pct"]:.1f} / +{top["biosolar_cooling_gain_mwh"]:.1f} MWh fark)</text>
    <text x="12" y="234" font-size="10" fill="#cbd5e1">Standart</text>
    <rect x="68" y="225" width="242" height="9" rx="4" fill="#0b1628"/>
    <rect x="68" y="225" width="228" height="9" rx="4" fill="#f59e0b"/>
    <text x="318" y="234" font-size="10" fill="#eef4ff">{top["annual_pv_std_mwh"]:.1f}</text>

    <text x="12" y="249" font-size="10" fill="#cbd5e1">Biyosolar</text>
    <rect x="68" y="240" width="242" height="9" rx="4" fill="#0b1628"/>
    <rect x="68" y="240" width="242" height="9" rx="4" fill="#10b981"/>
    <text x="318" y="249" font-size="10" font-weight="700" fill="#34d399">{top["annual_pv_bio_mwh"]:.1f}</text>

    <!-- XAI Box -->
    <rect x="0" y="266" width="384" height="138" rx="9" fill="#162642" stroke="#203658"/>
    <text x="12" y="285" font-size="11.5" font-weight="700" fill="#dbeafe">Açıklanabilir Yapay Zekâ (XAI) Karar Katkısı</text>

    <text x="12" y="308" font-size="10" fill="#cbd5e1">Güneş &amp; Sinerji</text>
    <rect x="135" y="299" width="195" height="9" rx="4" fill="#0b1628"/>
    <rect x="135" y="299" width="{round(1.95 * xai["solar_synergy"], 1)}" height="9" rx="4" fill="#10b981"/>
    <text x="340" y="308" font-size="10" font-weight="700" fill="#eef4ff">%{xai["solar_synergy"]:.0f}</text>

    <text x="12" y="330" font-size="10" fill="#cbd5e1">Termal Isı Adası (LST)</text>
    <rect x="135" y="321" width="195" height="9" rx="4" fill="#0b1628"/>
    <rect x="135" y="321" width="{round(1.95 * xai["thermal_uhi"], 1)}" height="9" rx="4" fill="#f59e0b"/>
    <text x="340" y="330" font-size="10" font-weight="700" fill="#eef4ff">%{xai["thermal_uhi"]:.0f}</text>

    <text x="12" y="352" font-size="10" fill="#cbd5e1">Yağmur Suyu &amp; Taşkın</text>
    <rect x="135" y="343" width="195" height="9" rx="4" fill="#0b1628"/>
    <rect x="135" y="343" width="{round(1.95 * xai["stormwater"], 1)}" height="9" rx="4" fill="#06b6d4"/>
    <text x="340" y="352" font-size="10" font-weight="700" fill="#eef4ff">%{xai["stormwater"]:.0f}</text>

    <text x="12" y="374" font-size="10" fill="#cbd5e1">Finansal Yatırım Verimi</text>
    <rect x="135" y="365" width="195" height="9" rx="4" fill="#0b1628"/>
    <rect x="135" y="365" width="{round(1.95 * xai["financial_roi"], 1)}" height="9" rx="4" fill="#a3e635"/>
    <text x="340" y="374" font-size="10" font-weight="700" fill="#eef4ff">%{xai["financial_roi"]:.0f}</text>

    <text x="12" y="395" font-size="9.5" fill="#9ab0d1">Yağmur suyu tutumu: {top["stormwater_retained_m3"]:.0f} m³/yıl • Kurulum: {top["installed_kwp"]:.0f} kWp</text>
  </g>
</svg>
"""
    OUT_SVG.write_text(svg, encoding="utf-8")
    print(f"Arayüz önizleme görseli üretildi: {OUT_SVG}")


if __name__ == "__main__":
    main()
