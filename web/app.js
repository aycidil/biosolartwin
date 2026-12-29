/**
 * BioSolarTwin — Çevrimdışı (Offline) 2.5B Biyosolar Çatı Dijital İkiz İstemcisi.
 *
 * Hem `python -m src.server` yerel REST API ile çalışır, hem de doğrudan
 * `web/index.html` çift tıklanarak açıldığında gömülü sentetik veri ve istemci
 * tarafı fizik motoruyla %100 offline çalışmaya devam eder.
 */

const FALLBACK_FEATURES = [
  { building_id: "SYN-BLD-01", name: "Örnek Veri Merkezi A (Sentetik)", building_type: "data_center", gross_roof_area_m2: 3200, height_m: 16, slope_deg: 2.0, azimuth_deg: 180, obstacle_ratio: 0.16, shading_factor_3d: 0.06, structural_reserve_kg_m2: 240, lst_uhi_anomaly_c: 6.8, albedo: 0.13, ndvi_surroundings: 0.11, cooling_demand_intensity: 1.75, stormwater_zone_weight: 0.88, coords: [[29.0192, 41.1068], [29.0204, 41.1068], [29.0204, 41.1075], [29.0192, 41.1075]] },
  { building_id: "SYN-BLD-02", name: "Örnek Mühendislik Fakültesi B (Sentetik)", building_type: "academic", gross_roof_area_m2: 2650, height_m: 18, slope_deg: 3.5, azimuth_deg: 175, obstacle_ratio: 0.14, shading_factor_3d: 0.09, structural_reserve_kg_m2: 185, lst_uhi_anomaly_c: 5.4, albedo: 0.16, ndvi_surroundings: 0.19, cooling_demand_intensity: 1.20, stormwater_zone_weight: 0.82, coords: [[29.0210, 41.1066], [29.0223, 41.1066], [29.0223, 41.1073], [29.0210, 41.1073]] },
  { building_id: "SYN-BLD-03", name: "Örnek Teknokent Ar-Ge Plaza (Sentetik)", building_type: "r_and_d", gross_roof_area_m2: 2100, height_m: 24, slope_deg: 2.5, azimuth_deg: 185, obstacle_ratio: 0.18, shading_factor_3d: 0.07, structural_reserve_kg_m2: 200, lst_uhi_anomaly_c: 6.1, albedo: 0.14, ndvi_surroundings: 0.14, cooling_demand_intensity: 1.45, stormwater_zone_weight: 0.79, coords: [[29.0230, 41.1067], [29.0241, 41.1067], [29.0241, 41.1075], [29.0230, 41.1075]] },
  { building_id: "SYN-BLD-04", name: "Örnek Merkez Kütüphane (Sentetik)", building_type: "academic", gross_roof_area_m2: 1950, height_m: 15, slope_deg: 4.0, azimuth_deg: 190, obstacle_ratio: 0.12, shading_factor_3d: 0.11, structural_reserve_kg_m2: 170, lst_uhi_anomaly_c: 4.9, albedo: 0.18, ndvi_surroundings: 0.24, cooling_demand_intensity: 1.30, stormwater_zone_weight: 0.85, coords: [[29.0212, 41.1052], [29.0224, 41.1052], [29.0224, 41.1059], [29.0212, 41.1059]] },
  { building_id: "SYN-BLD-05", name: "Örnek Şebeke Santral Binası (Sentetik)", building_type: "data_center", gross_roof_area_m2: 1550, height_m: 12, slope_deg: 1.8, azimuth_deg: 180, obstacle_ratio: 0.15, shading_factor_3d: 0.05, structural_reserve_kg_m2: 225, lst_uhi_anomaly_c: 6.5, albedo: 0.12, ndvi_surroundings: 0.10, cooling_demand_intensity: 1.65, stormwater_zone_weight: 0.91, coords: [[29.0191, 41.1053], [29.0201, 41.1053], [29.0201, 41.1060], [29.0191, 41.1060]] },
  { building_id: "SYN-BLD-06", name: "Örnek Hafif Çelik Lojistik Depo (Sentetik)", building_type: "warehouse", gross_roof_area_m2: 4200, height_m: 11, slope_deg: 12.0, azimuth_deg: 178, obstacle_ratio: 0.08, shading_factor_3d: 0.04, structural_reserve_kg_m2: 55, lst_uhi_anomaly_c: 5.8, albedo: 0.26, ndvi_surroundings: 0.15, cooling_demand_intensity: 0.35, stormwater_zone_weight: 0.65, coords: [[29.0248, 41.1064], [29.0265, 41.1064], [29.0265, 41.1074], [29.0248, 41.1074]] },
  { building_id: "SYN-BLD-07", name: "Örnek Kapalı Spor Kompleksi (Sentetik)", building_type: "sports", gross_roof_area_m2: 3600, height_m: 19, slope_deg: 15.0, azimuth_deg: 182, obstacle_ratio: 0.10, shading_factor_3d: 0.06, structural_reserve_kg_m2: 68, lst_uhi_anomaly_c: 4.7, albedo: 0.29, ndvi_surroundings: 0.28, cooling_demand_intensity: 0.75, stormwater_zone_weight: 0.70, coords: [[29.0247, 41.1048], [29.0263, 41.1048], [29.0263, 41.1057], [29.0247, 41.1057]] },
  { building_id: "SYN-BLD-08", name: "Örnek Güney Otopark Gölgeliği & Atölye (Sentetik)", building_type: "utility", gross_roof_area_m2: 1800, height_m: 9, slope_deg: 18.0, azimuth_deg: 170, obstacle_ratio: 0.09, shading_factor_3d: 0.08, structural_reserve_kg_m2: 48, lst_uhi_anomaly_c: 5.1, albedo: 0.22, ndvi_surroundings: 0.16, cooling_demand_intensity: 0.40, stormwater_zone_weight: 0.60, coords: [[29.0229, 41.1038], [29.0242, 41.1038], [29.0242, 41.1045], [29.0229, 41.1045]] },
  { building_id: "SYN-BLD-09", name: "Örnek Kule Arkası Gölgeli Sosyal Merkez (Sentetik)", building_type: "office", gross_roof_area_m2: 1650, height_m: 10, slope_deg: 3.0, azimuth_deg: 200, obstacle_ratio: 0.15, shading_factor_3d: 0.39, structural_reserve_kg_m2: 165, lst_uhi_anomaly_c: 5.9, albedo: 0.15, ndvi_surroundings: 0.12, cooling_demand_intensity: 1.15, stormwater_zone_weight: 0.94, coords: [[29.0230, 41.1053], [29.0240, 41.1053], [29.0240, 41.1060], [29.0230, 41.1060]] },
  { building_id: "SYN-BLD-10", name: "Örnek Çukur Havza Konferans Salonu (Sentetik)", building_type: "academic", gross_roof_area_m2: 1400, height_m: 11, slope_deg: 4.5, azimuth_deg: 265, obstacle_ratio: 0.17, shading_factor_3d: 0.36, structural_reserve_kg_m2: 155, lst_uhi_anomaly_c: 5.5, albedo: 0.17, ndvi_surroundings: 0.13, cooling_demand_intensity: 1.10, stormwater_zone_weight: 0.92, coords: [[29.0209, 41.1039], [29.0220, 41.1039], [29.0220, 41.1046], [29.0209, 41.1046]] },
  { building_id: "SYN-BLD-11", name: "Örnek Yurt ve Yaşam Bloğu C (Sentetik)", building_type: "office", gross_roof_area_m2: 2300, height_m: 21, slope_deg: 2.8, azimuth_deg: 172, obstacle_ratio: 0.19, shading_factor_3d: 0.10, structural_reserve_kg_m2: 160, lst_uhi_anomaly_c: 5.2, albedo: 0.15, ndvi_surroundings: 0.21, cooling_demand_intensity: 1.25, stormwater_zone_weight: 0.78, coords: [[29.0190, 41.1038], [29.0203, 41.1038], [29.0203, 41.1046], [29.0190, 41.1046]] },
  { building_id: "SYN-BLD-12", name: "Örnek Dik Kırma Çatılı Tarihi İdari Bina (Sentetik)", building_type: "heritage", gross_roof_area_m2: 1150, height_m: 14, slope_deg: 39.5, azimuth_deg: 335, obstacle_ratio: 0.28, shading_factor_3d: 0.31, structural_reserve_kg_m2: 22, lst_uhi_anomaly_c: 3.4, albedo: 0.24, ndvi_surroundings: 0.35, cooling_demand_intensity: 0.70, stormwater_zone_weight: 0.55, coords: [[29.0176, 41.1054], [29.0185, 41.1054], [29.0185, 41.1061], [29.0176, 41.1061]] },
  { building_id: "SYN-BLD-13", name: "Örnek Yoğun Tesisatlı ve Ağaç Gölgeli Ek Bina (Sentetik)", building_type: "utility", gross_roof_area_m2: 850, height_m: 8, slope_deg: 6.0, azimuth_deg: 310, obstacle_ratio: 0.44, shading_factor_3d: 0.53, structural_reserve_kg_m2: 95, lst_uhi_anomaly_c: 2.3, albedo: 0.21, ndvi_surroundings: 0.45, cooling_demand_intensity: 0.50, stormwater_zone_weight: 0.50, coords: [[29.0176, 41.1068], [29.0184, 41.1068], [29.0184, 41.1073], [29.0176, 41.1073]] },
  { building_id: "SYN-BLD-14", name: "Örnek İnovasyon Kuluçka Merkezi (Sentetik)", building_type: "r_and_d", gross_roof_area_m2: 1750, height_m: 17, slope_deg: 2.2, azimuth_deg: 184, obstacle_ratio: 0.13, shading_factor_3d: 0.08, structural_reserve_kg_m2: 190, lst_uhi_anomaly_c: 5.7, albedo: 0.14, ndvi_surroundings: 0.17, cooling_demand_intensity: 1.35, stormwater_zone_weight: 0.84, coords: [[29.0248, 41.1037], [29.0260, 41.1037], [29.0260, 41.1044], [29.0248, 41.1044]] }
];

const CLASS_COLORS = {
  BIOSOLAR_HYBRID: { fill: "#10b981", wall: "#065f46", bg: "rgba(16,185,129,0.18)", text: "#34d399" },
  STANDARD_PV: { fill: "#f59e0b", wall: "#92400e", bg: "rgba(245,158,11,0.18)", text: "#fbbf24" },
  EXTENSIVE_GREEN_ROOF: { fill: "#06b6d4", wall: "#155e75", bg: "rgba(6,182,212,0.18)", text: "#22d3ee" },
  NOT_SUITABLE: { fill: "#475569", wall: "#1e293b", bg: "rgba(100,116,139,0.22)", text: "#94a3b8" }
};

const CLASS_LABELS = {
  BIOSOLAR_HYBRID: "Biyosolar Hibrit (Yeşil Çatı + GES)",
  STANDARD_PV: "Standart Hafif GES",
  EXTENSIVE_GREEN_ROOF: "Ekstansif Yeşil Çatı (Su & İklim)",
  NOT_SUITABLE: "Mühendislik Kısıtı — Uygun Değil"
};

let currentPayload = null;
let selectedBuildingId = "SYN-BLD-01";

function clamp01(v) {
  return Math.max(0, Math.min(1, v));
}

function runLocalOfflineEngine(budgetTl, heatwaveExtraC) {
  const ghi = 1490.0;
  const precipM = 0.815;
  const elecPriceMwh = 4200.0;

  const buildings = FALLBACK_FEATURES.map((b) => {
    const usableVeg = b.gross_roof_area_m2 * (1 - b.obstacle_ratio);
    const pack = b.slope_deg <= 8 ? 0.70 : 0.76;
    const usablePv = usableVeg * pack * Math.max(0.35, 1 - 0.45 * b.shading_factor_3d);
    const kwp = usablePv * 0.215;

    let tiltAz = 0.99;
    if (b.slope_deg > 8) {
      const dev = (Math.abs(b.azimuth_deg - 180) * Math.PI) / 180;
      const orient = 0.84 + 0.16 * Math.cos(dev);
      const tiltPen = Math.max(0.65, 1 - 0.00028 * Math.pow(b.slope_deg - 28, 2));
      tiltAz = Math.max(0.55, Math.min(1.03, orient * tiltPen));
    }
    const effIrr = ghi * tiltAz * (1 - b.shading_factor_3d);

    const noctRise = ((45 - 20) / 800) * 760;
    const albedoBonus = Math.max(0, (0.25 - b.albedo) * 11.0);
    const tStd = 24.5 + heatwaveExtraC + b.lst_uhi_anomaly_c + albedoBonus + noctRise;
    const tDrop = Math.min(8.6, Math.max(4.6, 3.8 + 0.42 * b.lst_uhi_anomaly_c + 0.55 * albedoBonus));
    const tBio = tStd - tDrop;

    const derStd = Math.max(0.68, 1 - 0.004 * Math.max(0, tStd - 25));
    const derBio = Math.max(0.72, 1 - 0.004 * Math.max(0, tBio - 25));
    const idealKwh = usablePv * effIrr * 0.215 * 0.86;
    const pvStdMwh = (idealKwh * derStd) / 1000;
    const pvBioMwh = (idealKwh * derBio) / 1000;
    const bioGainMwh = Math.max(0, pvBioMwh - pvStdMwh);
    const bioGainPct = pvStdMwh > 0 ? (bioGainMwh / pvStdMwh) * 100 : 0;

    const hvacMwh = (usableVeg * 5.5 * b.cooling_demand_intensity * (0.75 + 0.08 * (b.lst_uhi_anomaly_c + heatwaveExtraC))) / 1000;
    const stormM3 = usableVeg * precipM * (0.88 - 0.32);

    const pvCapex = kwp * 23500;
    const greenCapex = usableVeg * 1850;
    const bioCapex = (pvCapex + greenCapex) * 0.94;

    const stormVal = stormM3 * 38 * b.stormwater_zone_weight + usableVeg * 42;
    const netStd = Math.max(0, pvStdMwh * elecPriceMwh - pvCapex * 0.015);
    const netGreen = Math.max(0, hvacMwh * elecPriceMwh + stormVal - greenCapex * 0.015);
    const netBio = Math.max(0, (pvBioMwh + hvacMwh) * elecPriceMwh + stormVal - bioCapex * 0.015);

    const payStd = netStd > 1 ? pvCapex / netStd : 99;
    const payGreen = netGreen > 1 ? greenCapex / netGreen : 99;
    const payBio = netBio > 1 ? bioCapex / netBio : 99;

    let rec = "BIOSOLAR_HYBRID";
    let guardrail = false;
    let note = "Tüm 3B geometri ve statik yük ön-eleme kriterleri sağlandı.";

    if (b.structural_reserve_kg_m2 < 25) {
      rec = "NOT_SUITABLE"; guardrail = true;
      note = `Statik Güvenlik Kilidi: Ek yük rezervi (${b.structural_reserve_kg_m2} kg/m²) asgari hafif GES eşiğinin (25 kg/m²) altında.`;
    } else if (b.slope_deg > 35) {
      rec = "NOT_SUITABLE"; guardrail = true;
      note = `3B Geometri Kilidi: Çatı eğimi (${b.slope_deg}°) güvenli kurulum sınırını (35°) aşıyor.`;
    } else if (b.shading_factor_3d > 0.48) {
      rec = "NOT_SUITABLE"; guardrail = true;
      note = `3B Gölgeleme Kilidi: Yıllık gölge kaybı (%${Math.round(b.shading_factor_3d * 100)}) eşiği aşıyor.`;
    } else if (b.structural_reserve_kg_m2 < 110 || b.slope_deg > 15) {
      guardrail = true;
      rec = b.shading_factor_3d <= 0.32 ? "STANDARD_PV" : "NOT_SUITABLE";
      note = b.structural_reserve_kg_m2 < 110
        ? `Statik Kilit: Yük rezervi (${b.structural_reserve_kg_m2} kg/m²) biyosolar eşiğinin (110 kg/m²) altında olduğundan hafif Standart GES seçildi.`
        : `Eğim Kilidi: Çatı eğimi (${b.slope_deg}°) substrat sınırını (15°) aştığından Standart GES seçildi.`;
    } else if (b.shading_factor_3d > 0.32) {
      rec = "EXTENSIVE_GREEN_ROOF"; guardrail = true;
      note = `3B Gölge Filtresi: Gölge oranı (%${Math.round(b.shading_factor_3d * 100)}) GES verimini düşürdüğü için Ekstansif Yeşil Çatı seçildi.`;
    } else if (!(b.lst_uhi_anomaly_c >= 4.2 && b.cooling_demand_intensity >= 0.9 && payBio <= 9.5)) {
      rec = "STANDARD_PV";
    }

    let selCapex = 0, selMwh = 0, selBioExtra = 0, selStorm = 0, selCo2 = 0, selPay = 0;
    if (rec === "BIOSOLAR_HYBRID") {
      selCapex = bioCapex; selMwh = pvBioMwh + hvacMwh; selBioExtra = bioGainMwh;
      selStorm = stormM3; selCo2 = selMwh * 0.44 + usableVeg * 0.0018; selPay = payBio;
    } else if (rec === "STANDARD_PV") {
      selCapex = pvCapex; selMwh = pvStdMwh; selCo2 = pvStdMwh * 0.44; selPay = payStd;
    } else if (rec === "EXTENSIVE_GREEN_ROOF") {
      selCapex = greenCapex; selMwh = hvacMwh; selStorm = stormM3;
      selCo2 = hvacMwh * 0.44 + usableVeg * 0.0018; selPay = payGreen;
    }

    const specYield = kwp > 0 ? (pvBioMwh * 1000) / kwp : 0;
    const sSolar = clamp01((specYield - 850) / 520);
    const sThermal = clamp01(0.65 * ((b.lst_uhi_anomaly_c - 1.5) / 6.0) + 0.35 * (b.cooling_demand_intensity / 1.8));
    const sStorm = clamp01(0.6 * b.stormwater_zone_weight + 0.4 * (stormM3 / 1500));
    const sFin = rec === "NOT_SUITABLE" ? 0 : clamp01((11 - selPay) / 7.5);

    const cSolar = 0.35 * (rec === "BIOSOLAR_HYBRID" || rec === "STANDARD_PV" ? sSolar : 0.15 * sSolar);
    const cThermal = 0.25 * sThermal;
    const cStorm = 0.20 * (rec === "BIOSOLAR_HYBRID" || rec === "EXTENSIVE_GREEN_ROOF" ? sStorm : 0.20 * sStorm);
    const cFin = 0.20 * sFin;
    const raw = cSolar + cThermal + cStorm + cFin;
    const score = rec === "NOT_SUITABLE" ? +(15 * raw).toFixed(2) : +Math.min(99.5, 100 * raw + (rec === "BIOSOLAR_HYBRID" ? 8 : 0)).toFixed(2);
    const den = Math.max(raw, 1e-6);

    const explanation = rec === "BIOSOLAR_HYBRID"
      ? `+${b.lst_uhi_anomaly_c.toFixed(1)} °C yüzey ısı adası anomalisi nedeniyle biyosolar katman hücre sıcaklığını ${tDrop.toFixed(1)} °C düşürerek PV üretimini +%${bioGainPct.toFixed(1)} artırıyor ve yılda ${Math.round(stormM3)} m³ yağmur suyu tutuyor.`
      : `${note}`;

    return {
      ...b,
      recommended_class: rec,
      recommended_label_tr: CLASS_LABELS[rec],
      priority_score: score,
      guardrail_triggered: guardrail,
      guardrail_note_tr: note,
      explanation_tr: explanation,
      xai_contributions_pct: {
        solar_synergy: +((cSolar / den) * 100).toFixed(1),
        thermal_uhi: +((cThermal / den) * 100).toFixed(1),
        stormwater: +((cStorm / den) * 100).toFixed(1),
        financial_roi: +((cFin / den) * 100).toFixed(1)
      },
      usable_pv_area_m2: +usablePv.toFixed(1),
      installed_kwp: +kwp.toFixed(1),
      cell_temp_std_c: +tStd.toFixed(2),
      cell_temp_bio_c: +tBio.toFixed(2),
      biosolar_temp_drop_c: +tDrop.toFixed(2),
      annual_pv_std_mwh: +pvStdMwh.toFixed(2),
      annual_pv_bio_mwh: +pvBioMwh.toFixed(2),
      biosolar_cooling_gain_mwh: +bioGainMwh.toFixed(2),
      biosolar_cooling_gain_pct: +bioGainPct.toFixed(2),
      stormwater_retained_m3: +stormM3.toFixed(1),
      selected_capex_tl: Math.round(selCapex),
      selected_annual_mwh: +selMwh.toFixed(2),
      selected_extra_bio_mwh: +selBioExtra.toFixed(2),
      selected_stormwater_m3: +selStorm.toFixed(1),
      selected_co2_tons: +selCo2.toFixed(2),
      selected_payback_years: +selPay.toFixed(2),
      geometry: { type: "Polygon", coordinates: [b.coords] }
    };
  }).sort((a, b) => b.priority_score - a.priority_score);

  const candidates = buildings.filter((x) => x.recommended_class !== "NOT_SUITABLE" && x.selected_capex_tl > 0);
  const byEff = [...candidates].sort((a, b) => {
    const ea = (a.priority_score * (1 + 0.015 * a.selected_co2_tons)) / Math.pow(Math.max(a.selected_capex_tl / 1e6, 0.1), 0.45);
    const eb = (b.priority_score * (1 + 0.015 * b.selected_co2_tons)) / Math.pow(Math.max(b.selected_capex_tl / 1e6, 0.1), 0.45);
    return eb - ea;
  });

  let spent = 0;
  const selIds = new Set();
  for (const item of byEff) {
    if (spent + item.selected_capex_tl <= budgetTl) {
      spent += item.selected_capex_tl;
      selIds.add(item.building_id);
    }
  }

  let totMwh = 0, totBio = 0, totStorm = 0, totCo2 = 0, wPay = 0;
  for (const b of buildings) {
    b.in_selected_portfolio = selIds.has(b.building_id);
    if (b.in_selected_portfolio) {
      totMwh += b.selected_annual_mwh;
      totBio += b.selected_extra_bio_mwh;
      totStorm += b.selected_stormwater_m3;
      totCo2 += b.selected_co2_tons;
      wPay += b.selected_payback_years * b.selected_capex_tl;
    }
  }

  return {
    buildings,
    portfolio: {
      budget_limit_tl: budgetTl,
      total_capex_tl: spent,
      budget_utilization_pct: budgetTl > 0 ? +((spent / budgetTl) * 100).toFixed(1) : 0,
      selected_count: selIds.size,
      candidate_count: candidates.length,
      total_annual_energy_mwh: +totMwh.toFixed(2),
      total_biosolar_cooling_gain_mwh: +totBio.toFixed(2),
      total_stormwater_retained_m3: +totStorm.toFixed(1),
      total_co2_abated_tons: +totCo2.toFixed(2),
      weighted_payback_years: spent > 0 ? +(wPay / spent).toFixed(2) : 0,
      selected_building_ids: Array.from(selIds)
    }
  };
}

function fmtTL(val) {
  return `${(val / 1_000_000).toFixed(2).replace(".", ",")} M TL`;
}

async function refreshSimulation() {
  const budgetM = parseFloat(document.getElementById("budget-slider").value);
  const budgetTl = budgetM * 1_000_000;
  const heatC = parseFloat(document.getElementById("climate-select").value);
  document.getElementById("budget-display").textContent = `${budgetM.toFixed(1).replace(".", ",")} Milyon TL`;

  const modeEl = document.getElementById("mode-indicator");
  try {
    if (window.location.protocol.startsWith("http")) {
      const resp = await fetch(`/api/optimize?budget=${budgetTl}&heatwave_extra_c=${heatC}`);
      if (resp.ok) {
        currentPayload = await resp.json();
        modeEl.textContent = "Mod: Python Yerel API";
      } else {
        throw new Error("API fallback");
      }
    } else {
      throw new Error("file protocol");
    }
  } catch (_err) {
    currentPayload = runLocalOfflineEngine(budgetTl, heatC);
    modeEl.textContent = "Mod: Bağımsız Offline Motor";
  }

  renderKPIs();
  renderCampusMap();
  renderInspector();
  renderTable();
}

function renderKPIs() {
  const p = currentPayload.portfolio;
  document.getElementById("kpi-capex").textContent = fmtTL(p.total_capex_tl);
  document.getElementById("kpi-count").textContent = `${p.selected_count} / ${p.candidate_count} uygun bina seçildi (%${p.budget_utilization_pct} bütçe)`;
  document.getElementById("kpi-energy").textContent = `${p.total_annual_energy_mwh.toFixed(1)} MWh/yıl`;
  document.getElementById("kpi-biogain").textContent = `+${p.total_biosolar_cooling_gain_mwh.toFixed(1)} MWh/yıl`;
  document.getElementById("kpi-storm").textContent = `${Math.round(p.total_stormwater_retained_m3).toLocaleString("tr-TR")} m³/yıl`;
  document.getElementById("kpi-co2").textContent = `${p.total_co2_abated_tons.toFixed(1)} tCO₂e/yıl`;
  document.getElementById("kpi-payback").textContent = `Ağırlıklı geri dönüş: ${p.weighted_payback_years.toFixed(1)} yıl`;
}

function getRoofColors(b, layerMode) {
  if (layerMode === "thermal") {
    if (b.lst_uhi_anomaly_c >= 6.0) return { fill: "#ef4444", wall: "#7f1d1d" };
    if (b.lst_uhi_anomaly_c >= 5.0) return { fill: "#f97316", wall: "#7c2d12" };
    if (b.lst_uhi_anomaly_c >= 4.0) return { fill: "#eab308", wall: "#713f12" };
    return { fill: "#38bdf8", wall: "#0c4a6e" };
  }
  if (layerMode === "structural") {
    if (b.structural_reserve_kg_m2 >= 110 && b.shading_factor_3d <= 0.32) return { fill: "#10b981", wall: "#065f46" };
    if (b.structural_reserve_kg_m2 >= 25 && b.shading_factor_3d <= 0.48) return { fill: "#f59e0b", wall: "#78350f" };
    return { fill: "#ef4444", wall: "#7f1d1d" };
  }
  return CLASS_COLORS[b.recommended_class] || CLASS_COLORS.NOT_SUITABLE;
}

function renderCampusMap() {
  const svg = document.getElementById("campus-svg");
  const layerMode = document.getElementById("layer-select").value;
  const bldgs = currentPayload.buildings;

  const minLon = 29.0170, maxLon = 29.0271;
  const minLat = 41.1033, maxLat = 41.1080;

  function project(lon, lat) {
    const nx = (lon - minLon) / (maxLon - minLon);
    const ny = (maxLat - lat) / (maxLat - minLat);
    // Hafif 2.5B perspektif kaydırması
    const x = 65 + nx * 735 - ny * 34;
    const y = 48 + ny * 365;
    return [x, y];
  }

  let html = `
    <defs>
      <pattern id="grid" width="36" height="36" patternUnits="userSpaceOnUse">
        <path d="M 36 0 L 0 0 0 36" fill="none" stroke="#182b49" stroke-width="1"/>
      </pattern>
      <pattern id="solarHatch" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(25)">
        <line x1="0" y1="0" x2="0" y2="8" stroke="rgba(255,255,255,0.28)" stroke-width="2"/>
      </pattern>
    </defs>
    <rect width="880" height="470" fill="url(#grid)"/>
    <path d="M 30 245 Q 440 232 855 250" stroke="#1e3558" stroke-width="16" fill="none" stroke-linecap="round"/>
    <path d="M 335 25 L 305 448" stroke="#1e3558" stroke-width="12" fill="none"/>
  `;

  // Kuzeyden güneye çizim sırası (2.5B derinlik örtüşmesi için)
  const sortedForDraw = [...bldgs].sort((a, b) => {
    const la = a.geometry.coordinates[0][0][1];
    const lb = b.geometry.coordinates[0][0][1];
    return lb - la;
  });

  for (const b of sortedForDraw) {
    const ring = b.geometry.coordinates[0].slice(0, 4);
    const basePts = ring.map(([lon, lat]) => project(lon, lat));
    const extrude = Math.round(b.height_m * 0.95);
    const roofPts = basePts.map(([x, y]) => [x, y - extrude]);
    const colors = getRoofColors(b, layerMode);
    const isSelected = b.building_id === selectedBuildingId;
    const inPort = b.in_selected_portfolio;

    // Güney ve doğu yan duvarları (2.5B hacim etkisi)
    const southWall = [roofPts[3], roofPts[2], basePts[2], basePts[3]].map((p) => p.join(",")).join(" ");
    const eastWall = [roofPts[1], roofPts[2], basePts[2], basePts[1]].map((p) => p.join(",")).join(" ");
    const roofPoly = roofPts.map((p) => p.join(",")).join(" ");

    const cx = (roofPts[0][0] + roofPts[2][0]) / 2;
    const cy = (roofPts[0][1] + roofPts[2][1]) / 2;
    const stroke = isSelected ? "#ffffff" : (inPort ? "#ffc900" : "#0b1629");
    const strokeW = isSelected ? 3.0 : (inPort ? 2.2 : 1.1);
    const opacity = inPort || b.recommended_class === "NOT_SUITABLE" || isSelected ? 1.0 : 0.72;

    html += `<g class="bldg-group" data-id="${b.building_id}" opacity="${opacity}">`;
    html += `<polygon points="${southWall}" fill="${colors.wall}" stroke="#09111f" stroke-width="0.8"/>`;
    html += `<polygon points="${eastWall}" fill="${colors.wall}" opacity="0.85" stroke="#09111f" stroke-width="0.8"/>`;
    html += `<polygon class="roof-poly" points="${roofPoly}" fill="${colors.fill}" stroke="${stroke}" stroke-width="${strokeW}"/>`;

    if (layerMode === "decision" && (b.recommended_class === "BIOSOLAR_HYBRID" || b.recommended_class === "STANDARD_PV")) {
      html += `<polygon points="${roofPoly}" fill="url(#solarHatch)" pointer-events="none"/>`;
    }

    html += `<text x="${cx}" y="${cy - 2}" text-anchor="middle" fill="#06101e" font-size="10.5" font-weight="800" pointer-events="none">${b.building_id.replace("SYN-", "")}</text>`;
    html += `<text x="${cx}" y="${cy + 10}" text-anchor="middle" fill="#06101e" font-size="9.5" font-weight="700" pointer-events="none">${b.priority_score.toFixed(0)}p</text>`;
    html += `</g>`;
  }

  svg.innerHTML = html;
  svg.querySelectorAll(".bldg-group").forEach((el) => {
    el.addEventListener("click", () => {
      selectedBuildingId = el.getAttribute("data-id");
      renderCampusMap();
      renderInspector();
      renderTable();
    });
  });
}

function renderInspector() {
  const b = currentPayload.buildings.find((x) => x.building_id === selectedBuildingId) || currentPayload.buildings[0];
  if (!b) return;

  document.getElementById("insp-id").textContent = `${b.building_id} • ${b.in_selected_portfolio ? "PORTFÖYDE SEÇİLİ" : "PORTFÖY DIŞI"}`;
  document.getElementById("insp-name").textContent = b.name;
  document.getElementById("insp-score").textContent = b.priority_score.toFixed(1);

  const pill = document.getElementById("insp-class-pill");
  const cStyle = CLASS_COLORS[b.recommended_class];
  pill.textContent = b.recommended_label_tr;
  pill.style.background = cStyle.bg;
  pill.style.color = cStyle.text;
  pill.style.border = `1px solid ${cStyle.fill}`;

  const gBox = document.getElementById("insp-guardrail");
  gBox.textContent = b.guardrail_note_tr;
  gBox.className = b.guardrail_triggered ? "guardrail-box warn" : "guardrail-box";

  document.getElementById("tel-area").textContent = `${b.gross_roof_area_m2} / ${Math.round(b.usable_pv_area_m2)} m²`;
  document.getElementById("tel-slope").textContent = `${b.slope_deg}° / ${b.azimuth_deg}°`;
  document.getElementById("tel-shade").textContent = `%${Math.round(b.shading_factor_3d * 100)} / %${Math.round(b.obstacle_ratio * 100)}`;
  document.getElementById("tel-struct").textContent = `${b.structural_reserve_kg_m2} kg/m²`;
  document.getElementById("tel-lst").textContent = `+${b.lst_uhi_anomaly_c.toFixed(1)} °C`;
  document.getElementById("tel-kwp").textContent = b.recommended_class === "NOT_SUITABLE"
    ? "0 kWp"
    : `${Math.round(b.installed_kwp)} kWp / ${b.selected_payback_years.toFixed(1)} yıl`;

  document.getElementById("comp-temp-text").textContent = `-${b.biosolar_temp_drop_c.toFixed(1)} °C soğutma`;
  document.getElementById("val-temp-std").textContent = `${b.cell_temp_std_c.toFixed(1)} °C`;
  document.getElementById("val-temp-bio").textContent = `${b.cell_temp_bio_c.toFixed(1)} °C`;
  document.getElementById("bar-temp-std").style.width = `${Math.min(100, (b.cell_temp_std_c / 75) * 100)}%`;
  document.getElementById("bar-temp-bio").style.width = `${Math.min(100, (b.cell_temp_bio_c / 75) * 100)}%`;

  document.getElementById("comp-mwh-text").textContent = `+%${b.biosolar_cooling_gain_pct.toFixed(1)} (+${b.biosolar_cooling_gain_mwh.toFixed(1)} MWh)`;
  const maxMwh = Math.max(b.annual_pv_bio_mwh, 1);
  document.getElementById("val-mwh-std").textContent = `${b.annual_pv_std_mwh.toFixed(1)}`;
  document.getElementById("val-mwh-bio").textContent = `${b.annual_pv_bio_mwh.toFixed(1)}`;
  document.getElementById("bar-mwh-std").style.width = `${(b.annual_pv_std_mwh / maxMwh) * 100}%`;
  document.getElementById("bar-mwh-bio").style.width = "100%";

  document.getElementById("insp-explanation").textContent = b.explanation_tr;
  const xai = b.xai_contributions_pct;
  const xaiItems = [
    ["Güneş & Sinerji", xai.solar_synergy, "#10b981"],
    ["Termal Isı Adası (LST)", xai.thermal_uhi, "#f59e0b"],
    ["Yağmur Suyu & Taşkın", xai.stormwater, "#06b6d4"],
    ["Finansal Yatırım Verimi", xai.financial_roi, "#a3e635"]
  ];
  document.getElementById("xai-bars").innerHTML = xaiItems.map(([label, pct, col]) => `
    <div class="xai-row">
      <span>${label}</span>
      <div class="bar-track"><div class="bar-fill" style="width:${pct}%;background:${col}"></div></div>
      <strong>%${pct.toFixed(0)}</strong>
    </div>
  `).join("");
}

function renderTable() {
  const tbody = document.getElementById("ranking-tbody");
  tbody.innerHTML = currentPayload.buildings.map((b, idx) => `
    <tr class="${b.building_id === selectedBuildingId ? "active-row" : ""}" data-id="${b.building_id}">
      <td>${idx + 1}</td>
      <td><strong>${b.building_id}</strong></td>
      <td>${b.name}</td>
      <td style="color:${CLASS_COLORS[b.recommended_class].text}">${b.recommended_label_tr}</td>
      <td><strong>${b.priority_score.toFixed(1)}</strong></td>
      <td class="${b.in_selected_portfolio ? "port-yes" : ""}">${b.in_selected_portfolio ? "EVET" : "-"}</td>
      <td>${b.selected_capex_tl > 0 ? fmtTL(b.selected_capex_tl) : "-"}</td>
      <td>${b.selected_annual_mwh.toFixed(1)} MWh</td>
      <td>${b.recommended_class === "BIOSOLAR_HYBRID" ? `+${b.biosolar_cooling_gain_mwh.toFixed(1)} MWh (+%${b.biosolar_cooling_gain_pct.toFixed(1)})` : "-"}</td>
      <td>${b.selected_stormwater_m3 > 0 ? `${Math.round(b.selected_stormwater_m3)} m³` : "-"}</td>
      <td>${b.selected_co2_tons.toFixed(1)} t</td>
      <td>${b.selected_payback_years > 0 ? `${b.selected_payback_years.toFixed(1)} yıl` : "-"}</td>
    </tr>
  `).join("");

  tbody.querySelectorAll("tr").forEach((tr) => {
    tr.addEventListener("click", () => {
      selectedBuildingId = tr.getAttribute("data-id");
      renderCampusMap();
      renderInspector();
      renderTable();
    });
  });
}

function downloadCsv() {
  if (!currentPayload) return;
  const headers = ["Sira", "Bina_ID", "Bina_Adi", "Onerilen_Sinif", "Skor", "Portfoyde", "CAPEX_TL", "Yillik_Enerji_MWh", "Biyosolar_Ek_MWh", "Yagmur_Suyu_m3", "CO2_Ton"];
  const rows = currentPayload.buildings.map((b, i) => [
    i + 1,
    b.building_id,
    `"${b.name}"`,
    b.recommended_class,
    b.priority_score,
    b.in_selected_portfolio ? "EVET" : "HAYIR",
    b.selected_capex_tl,
    b.selected_annual_mwh,
    b.biosolar_cooling_gain_mwh,
    b.selected_stormwater_m3,
    b.selected_co2_tons
  ].join(","));

  const blob = new Blob(["\uFEFF" + [headers.join(","), ...rows].join("\n")], { type: "text/csv;charset=utf-8;" });
  const url = URL.createObjectURL(blob);
  const a = document.createElement("a");
  a.href = url;
  a.download = "biosolartwin_sentetik_portfoy_siralamasi.csv";
  a.click();
  URL.revokeObjectURL(url);
}

document.getElementById("budget-slider").addEventListener("input", refreshSimulation);
document.getElementById("climate-select").addEventListener("change", refreshSimulation);
document.getElementById("layer-select").addEventListener("change", renderCampusMap);
document.getElementById("export-csv-btn").addEventListener("click", downloadCsv);

refreshSimulation();
