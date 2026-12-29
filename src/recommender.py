"""BioSolarTwin Açıklanabilir Yapay Zekâ (XAI) karar ve portföy optimizasyon motoru."""

from __future__ import annotations

from typing import Any, Dict, List

from .models import (
    CLASS_BIOSOLAR,
    CLASS_GREEN_ROOF,
    CLASS_LABELS_TR,
    CLASS_NOT_SUITABLE,
    CLASS_STANDARD_PV,
    BuildingInput,
    RecommendationResult,
    SimulationConfig,
)
from .physics import simulate_building_physics


def _clamp01(value: float) -> float:
    return max(0.0, min(1.0, value))


def evaluate_building(
    building: BuildingInput,
    config: SimulationConfig | None = None,
) -> RecommendationResult:
    """Bina için mühendislik güvenlik kilitlerini ve 4 kriterli XAI kararını üretir."""
    cfg = config or SimulationConfig()
    phys = simulate_building_physics(building, cfg)

    # Normalize alt skorlar (0..1)
    specific_yield_kwh_kwp = (
        (phys.annual_pv_bio_mwh * 1000.0 / phys.installed_kwp) if phys.installed_kwp > 0 else 0.0
    )
    s_solar = _clamp01((specific_yield_kwh_kwp - 850.0) / 520.0)
    s_thermal = _clamp01(
        0.65 * ((building.lst_uhi_anomaly_c - 1.5) / 6.0)
        + 0.35 * (building.cooling_demand_intensity / 1.8)
    )
    s_storm = _clamp01(
        0.60 * building.stormwater_zone_weight
        + 0.40 * (phys.stormwater_retained_m3 / 1500.0)
    )

    # Ağırlıklar: Güneş & Sinerji %35, Termal Isı Adası %25, Hidroloji %20, Finansal ROI %20
    w_solar, w_thermal, w_storm, w_fin = 0.35, 0.25, 0.20, 0.20

    guardrail_triggered = False
    guardrail_note_tr = "Tüm 3B geometri ve statik yük ön-eleme kriterleri sağlandı."

    # 1. Aşama: Zorunlu Mühendislik Güvenlik Kilitleri (Hard Guardrails)
    if building.structural_reserve_kg_m2 < cfg.min_structural_pv_kg_m2:
        rec_class = CLASS_NOT_SUITABLE
        guardrail_triggered = True
        guardrail_note_tr = (
            f"Statik Güvenlik Kilidi: Ek yük rezervi ({building.structural_reserve_kg_m2:.0f} kg/m²) "
            f"asgari hafif GES eşiğinin ({cfg.min_structural_pv_kg_m2:.0f} kg/m²) altında."
        )
    elif building.slope_deg > cfg.max_slope_pv_deg:
        rec_class = CLASS_NOT_SUITABLE
        guardrail_triggered = True
        guardrail_note_tr = (
            f"3B Geometri Kilidi: Çatı eğimi ({building.slope_deg:.1f}°) güvenli kurulum "
            f"sınırını ({cfg.max_slope_pv_deg:.0f}°) aşıyor."
        )
    elif building.shading_factor_3d > cfg.max_shading_any:
        rec_class = CLASS_NOT_SUITABLE
        guardrail_triggered = True
        guardrail_note_tr = (
            f"3B Gölgeleme Kilidi: Yıllık gölge kaybı (%{building.shading_factor_3d * 100:.0f}) "
            f"ekonomik ve biyolojik eşiği aşıyor."
        )
    elif (
        building.structural_reserve_kg_m2 < cfg.min_structural_biosolar_kg_m2
        or building.slope_deg > cfg.max_slope_biosolar_deg
    ):
        # Yeşil çatı elenir; gölge uygun ise Standart Hafif GES
        guardrail_triggered = True
        if building.shading_factor_3d <= cfg.max_shading_pv:
            rec_class = CLASS_STANDARD_PV
            if building.structural_reserve_kg_m2 < cfg.min_structural_biosolar_kg_m2:
                guardrail_note_tr = (
                    f"Statik Kilit: Yük rezervi ({building.structural_reserve_kg_m2:.0f} kg/m²) "
                    f"suya doygun biyosolar eşiğinin ({cfg.min_structural_biosolar_kg_m2:.0f} kg/m²) "
                    "altında olduğundan hafif Standart GES seçildi."
                )
            else:
                guardrail_note_tr = (
                    f"Eğim Kilidi: Çatı eğimi ({building.slope_deg:.1f}°) substrat stabilite "
                    f"sınırını ({cfg.max_slope_biosolar_deg:.0f}°) aştığından Standart GES seçildi."
                )
        else:
            rec_class = CLASS_NOT_SUITABLE
            guardrail_note_tr = "Statik/eğim kısıtı biyosoları, yüksek gölge ise GES'i eliyor."
    elif building.shading_factor_3d > cfg.max_shading_pv:
        # Statik uygun fakat 3B gölge PV için yüksek -> Ekstansif Yeşil Çatı (Su & İklim)
        rec_class = CLASS_GREEN_ROOF
        guardrail_triggered = True
        guardrail_note_tr = (
            f"3B Gölge Filtresi: Gölge oranı (%{building.shading_factor_3d * 100:.0f}) GES verimini "
            "düşürdüğü için yağmur suyu ve yalıtım odaklı Ekstansif Yeşil Çatı seçildi."
        )
    else:
        # Hem Biyosolar hem Standart GES teknik olarak mümkün: çok-amaçlı fayda karşılaştırması
        bio_fin = phys.financials[CLASS_BIOSOLAR]
        if (
            building.lst_uhi_anomaly_c >= 4.2
            and building.cooling_demand_intensity >= 0.90
            and bio_fin.simple_payback_years <= 9.5
        ):
            rec_class = CLASS_BIOSOLAR
        else:
            rec_class = CLASS_STANDARD_PV

    # Seçilen sınıfın finansal performansına göre s_fin
    if rec_class == CLASS_NOT_SUITABLE:
        s_fin = 0.0
        selected_capex = 0.0
        selected_mwh = 0.0
        selected_extra_bio_mwh = 0.0
        selected_storm_m3 = 0.0
        selected_co2 = 0.0
        selected_payback = 0.0
        selected_npv = 0.0
    else:
        fin = phys.financials[rec_class]
        s_fin = _clamp01((11.0 - fin.simple_payback_years) / 7.5)
        selected_capex = fin.capex_tl
        selected_payback = fin.simple_payback_years
        selected_npv = fin.npv_20yr_tl
        if rec_class == CLASS_BIOSOLAR:
            selected_mwh = phys.annual_pv_bio_mwh + phys.hvac_thermal_savings_mwh_eq
            selected_extra_bio_mwh = phys.biosolar_cooling_gain_mwh
            selected_storm_m3 = phys.stormwater_retained_m3
            selected_co2 = phys.co2_abated_bio_tons
        elif rec_class == CLASS_STANDARD_PV:
            selected_mwh = phys.annual_pv_std_mwh
            selected_extra_bio_mwh = 0.0
            selected_storm_m3 = 0.0
            selected_co2 = phys.co2_abated_std_tons
        else:
            selected_mwh = phys.hvac_thermal_savings_mwh_eq
            selected_extra_bio_mwh = 0.0
            selected_storm_m3 = phys.stormwater_retained_m3
            selected_co2 = phys.co2_abated_green_tons

    # Sınıf bağlamına göre alt skor geçerliliği
    c_solar = w_solar * (s_solar if rec_class in (CLASS_BIOSOLAR, CLASS_STANDARD_PV) else 0.15 * s_solar)
    c_thermal = w_thermal * s_thermal
    c_storm = w_storm * (s_storm if rec_class in (CLASS_BIOSOLAR, CLASS_GREEN_ROOF) else 0.20 * s_storm)
    c_fin = w_fin * s_fin

    raw_total = c_solar + c_thermal + c_storm + c_fin
    if rec_class == CLASS_NOT_SUITABLE:
        priority_score = round(15.0 * raw_total, 2)
    else:
        bonus = 8.0 if rec_class == CLASS_BIOSOLAR else 0.0
        priority_score = min(99.5, round(100.0 * raw_total + bonus, 2))

    denom = max(raw_total, 1e-6)
    xai_pct = {
        "solar_synergy": round((c_solar / denom) * 100.0, 1),
        "thermal_uhi": round((c_thermal / denom) * 100.0, 1),
        "stormwater": round((c_storm / denom) * 100.0, 1),
        "financial_roi": round((c_fin / denom) * 100.0, 1),
    }

    explanation_tr = _build_explanation_tr(building, phys, rec_class, guardrail_note_tr)

    return RecommendationResult(
        building=building,
        physics=phys,
        recommended_class=rec_class,
        recommended_label_tr=CLASS_LABELS_TR[rec_class],
        priority_score=priority_score,
        guardrail_triggered=guardrail_triggered,
        guardrail_note_tr=guardrail_note_tr,
        xai_contributions_pct=xai_pct,
        explanation_tr=explanation_tr,
        selected_capex_tl=selected_capex,
        selected_annual_mwh=selected_mwh,
        selected_extra_bio_mwh=selected_extra_bio_mwh,
        selected_stormwater_m3=selected_storm_m3,
        selected_co2_tons=selected_co2,
        selected_payback_years=selected_payback,
        selected_npv_tl=selected_npv,
    )


def _build_explanation_tr(building: BuildingInput, phys: Any, rec_class: str, guardrail: str) -> str:
    if rec_class == CLASS_BIOSOLAR:
        return (
            f"+{building.lst_uhi_anomaly_c:.1f} °C yüzey ısı adası anomalisi ve yüksek soğutma talebi "
            f"nedeniyle biyosolar katman hücre sıcaklığını {phys.biosolar_temp_drop_c:.1f} °C düşürerek "
            f"PV üretimini +%{phys.biosolar_cooling_gain_pct:.1f} (+{phys.biosolar_cooling_gain_mwh:.1f} MWh/yıl) "
            f"artırıyor ve yılda {phys.stormwater_retained_m3:.0f} m³ yağmur suyu tutuyor."
        )
    if rec_class == CLASS_STANDARD_PV:
        return (
            f"{guardrail} Güçlü güneşlenme ({phys.effective_irradiance_kwh_m2:.0f} kWh/m²/yıl) ile "
            f"{phys.installed_kwp:.0f} kWp hafif GES yılda {phys.annual_pv_std_mwh:.1f} MWh temiz elektrik üretir."
        )
    if rec_class == CLASS_GREEN_ROOF:
        return (
            f"{guardrail} Buna karşılık {building.structural_reserve_kg_m2:.0f} kg/m² statik rezerv ile "
            f"yılda {phys.stormwater_retained_m3:.0f} m³ taşkın suyu tutumu ve "
            f"{phys.hvac_thermal_savings_mwh_eq:.1f} MWh eşdeğeri bina yalıtım kazancı sağlanır."
        )
    return f"{guardrail} Yatırım bütçesi diğer yüksek verimli çatılara yönlendirilmelidir."


def evaluate_all_buildings(
    buildings: List[BuildingInput],
    config: SimulationConfig | None = None,
) -> List[RecommendationResult]:
    """Tüm binaları değerlendirir ve öncelik skoruna göre azalan sırada döndürür."""
    results = [evaluate_building(b, config) for b in buildings]
    results.sort(key=lambda r: r.priority_score, reverse=True)
    return results


def optimize_portfolio(
    results: List[RecommendationResult],
    budget_tl: float,
) -> Dict[str, Any]:
    """Verilen CAPEX bütçesi (TL) altında birim yatırım faydası en yüksek binaları seçer."""
    safe_budget = max(0.0, float(budget_tl))
    candidates = [
        r for r in results if r.recommended_class != CLASS_NOT_SUITABLE and r.selected_capex_tl > 0
    ]

    # Fayda yoğunluğu: öncelik skoru * (NPV pozitifliği + karbon/enerji verimi) / milyon TL CAPEX
    def efficiency_key(r: RecommendationResult) -> float:
        capex_m = max(r.selected_capex_tl / 1_000_000.0, 0.1)
        utility = r.priority_score * (1.0 + 0.015 * r.selected_co2_tons)
        return utility / (capex_m ** 0.45)

    ranked = sorted(candidates, key=efficiency_key, reverse=True)

    selected: List[RecommendationResult] = []
    spent_tl = 0.0
    for item in ranked:
        if spent_tl + item.selected_capex_tl <= safe_budget:
            selected.append(item)
            spent_tl += item.selected_capex_tl

    selected.sort(key=lambda r: r.priority_score, reverse=True)

    total_mwh = sum(r.selected_annual_mwh for r in selected)
    total_extra_bio_mwh = sum(r.selected_extra_bio_mwh for r in selected)
    total_storm_m3 = sum(r.selected_stormwater_m3 for r in selected)
    total_co2 = sum(r.selected_co2_tons for r in selected)
    total_npv = sum(r.selected_npv_tl for r in selected)
    weighted_payback = (
        sum(r.selected_payback_years * r.selected_capex_tl for r in selected) / spent_tl
        if spent_tl > 0
        else 0.0
    )

    class_counts: Dict[str, int] = {
        CLASS_BIOSOLAR: 0,
        CLASS_STANDARD_PV: 0,
        CLASS_GREEN_ROOF: 0,
    }
    for r in selected:
        if r.recommended_class in class_counts:
            class_counts[r.recommended_class] += 1

    return {
        "is_synthetic": True,
        "budget_limit_tl": round(safe_budget, 0),
        "total_capex_tl": round(spent_tl, 0),
        "budget_utilization_pct": round((spent_tl / safe_budget) * 100.0, 1) if safe_budget > 0 else 0.0,
        "selected_count": len(selected),
        "candidate_count": len(candidates),
        "class_counts": class_counts,
        "total_annual_energy_mwh": round(total_mwh, 2),
        "total_biosolar_cooling_gain_mwh": round(total_extra_bio_mwh, 2),
        "total_stormwater_retained_m3": round(total_storm_m3, 1),
        "total_co2_abated_tons": round(total_co2, 2),
        "total_npv_20yr_tl": round(total_npv, 0),
        "weighted_payback_years": round(weighted_payback, 2),
        "selected_building_ids": [r.building.building_id for r in selected],
    }
