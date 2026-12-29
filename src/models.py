"""BioSolarTwin veri yapıları ve varsayılan fiziksel/ekonomik parametreler.

Not: Tüm ekonomik birim maliyetler ve iklim katsayıları örnek/sentetik simülasyon
referans değerleri olup yerel/offline senaryo analizinde kullanıcı tarafından
değiştirilebilir.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass, field
from typing import Any, Dict, List


CLASS_BIOSOLAR = "BIOSOLAR_HYBRID"
CLASS_STANDARD_PV = "STANDARD_PV"
CLASS_GREEN_ROOF = "EXTENSIVE_GREEN_ROOF"
CLASS_NOT_SUITABLE = "NOT_SUITABLE"

CLASS_LABELS_TR: Dict[str, str] = {
    CLASS_BIOSOLAR: "Biyosolar Hibrit (Yeşil Çatı + GES)",
    CLASS_STANDARD_PV: "Standart Hafif GES",
    CLASS_GREEN_ROOF: "Ekstansif Yeşil Çatı (Su & İklim)",
    CLASS_NOT_SUITABLE: "Mühendislik Kısıtı — Uygun Değil",
}


@dataclass(frozen=True)
class SimulationConfig:
    """Fiziksel ve tekno-ekonomik simülasyon konfigürasyonu (örnek referans değerler)."""

    annual_ghi_kwh_m2: float = 1490.0
    annual_precip_mm: float = 815.0
    ambient_daytime_temp_c: float = 24.5
    heatwave_extra_temp_c: float = 0.0

    # PV modül parametreleri (Kristal Silisyum referans)
    pv_efficiency_stc: float = 0.215
    pv_temp_coeff_per_c: float = -0.0040
    pv_noct_c: float = 45.0
    pv_base_pr: float = 0.86
    effective_irradiance_w_m2: float = 760.0

    # Hidrolojik ve çevresel katsayılar
    runoff_coeff_bare: float = 0.88
    runoff_coeff_biosolar: float = 0.32
    grid_emission_factor_t_per_mwh: float = 0.44
    veg_carbon_seq_t_per_m2_yr: float = 0.0018

    # Mühendislik güvenlik eşikleri (Hard Guardrails)
    min_structural_pv_kg_m2: float = 25.0
    min_structural_biosolar_kg_m2: float = 110.0
    max_slope_biosolar_deg: float = 15.0
    max_slope_pv_deg: float = 35.0
    max_shading_pv: float = 0.32
    max_shading_any: float = 0.48

    # Örnek/sentetik ekonomik parametreler (TL)
    electricity_price_tl_per_kwh: float = 4.20
    stormwater_benefit_tl_per_m3: float = 38.0
    pv_capex_tl_per_kwp: float = 23500.0
    green_substrate_capex_tl_per_m2: float = 1850.0
    annual_opex_ratio: float = 0.015
    discount_rate: float = 0.12
    project_lifetime_years: int = 20


@dataclass(frozen=True)
class BuildingInput:
    """3B fotogrametri/LiDAR ve uydu katmanlarından gelen bina çatı öznitelikleri."""

    building_id: str
    name: str
    building_type: str
    gross_roof_area_m2: float
    height_m: float
    slope_deg: float
    azimuth_deg: float
    obstacle_ratio: float
    shading_factor_3d: float
    structural_reserve_kg_m2: float
    lst_uhi_anomaly_c: float
    albedo: float
    ndvi_surroundings: float
    cooling_demand_intensity: float
    stormwater_zone_weight: float
    is_synthetic: bool = True
    geometry: Dict[str, Any] = field(default_factory=dict)

    @classmethod
    def from_geojson_feature(cls, feature: Dict[str, Any]) -> "BuildingInput":
        props = feature.get("properties", {})
        return cls(
            building_id=str(props["building_id"]),
            name=str(props["name"]),
            building_type=str(props.get("building_type", "office")),
            gross_roof_area_m2=float(props["gross_roof_area_m2"]),
            height_m=float(props.get("height_m", 12.0)),
            slope_deg=float(props["slope_deg"]),
            azimuth_deg=float(props["azimuth_deg"]),
            obstacle_ratio=float(props["obstacle_ratio"]),
            shading_factor_3d=float(props["shading_factor_3d"]),
            structural_reserve_kg_m2=float(props["structural_reserve_kg_m2"]),
            lst_uhi_anomaly_c=float(props["lst_uhi_anomaly_c"]),
            albedo=float(props.get("albedo", 0.16)),
            ndvi_surroundings=float(props.get("ndvi_surroundings", 0.20)),
            cooling_demand_intensity=float(props.get("cooling_demand_intensity", 1.0)),
            stormwater_zone_weight=float(props.get("stormwater_zone_weight", 0.75)),
            is_synthetic=bool(props.get("is_synthetic", True)),
            geometry=feature.get("geometry", {}),
        )


@dataclass(frozen=True)
class OptionFinancials:
    """Belirli bir çatı müdahale senaryosunun maliyet ve getiri özeti."""

    option_code: str
    capex_tl: float
    annual_net_benefit_tl: float
    simple_payback_years: float
    npv_20yr_tl: float


@dataclass(frozen=True)
class PhysicsResult:
    """Bina bazlı standart GES vs. biyosolar çatı fiziksel simülasyon çıktıları."""

    usable_veg_area_m2: float
    usable_pv_area_m2: float
    installed_kwp: float
    effective_irradiance_kwh_m2: float
    cell_temp_std_c: float
    cell_temp_bio_c: float
    biosolar_temp_drop_c: float
    annual_pv_std_mwh: float
    annual_pv_bio_mwh: float
    biosolar_cooling_gain_mwh: float
    biosolar_cooling_gain_pct: float
    hvac_thermal_savings_mwh_eq: float
    stormwater_retained_m3: float
    co2_abated_std_tons: float
    co2_abated_bio_tons: float
    co2_abated_green_tons: float
    financials: Dict[str, OptionFinancials]


@dataclass(frozen=True)
class RecommendationResult:
    """Açıklanabilir karar motoru (XAI) çıktısı."""

    building: BuildingInput
    physics: PhysicsResult
    recommended_class: str
    recommended_label_tr: str
    priority_score: float
    guardrail_triggered: bool
    guardrail_note_tr: str
    xai_contributions_pct: Dict[str, float]
    explanation_tr: str
    selected_capex_tl: float
    selected_annual_mwh: float
    selected_extra_bio_mwh: float
    selected_stormwater_m3: float
    selected_co2_tons: float
    selected_payback_years: float
    selected_npv_tl: float

    def to_summary_dict(self) -> Dict[str, Any]:
        return {
            "building_id": self.building.building_id,
            "name": self.building.name,
            "building_type": self.building.building_type,
            "is_synthetic": self.building.is_synthetic,
            "gross_roof_area_m2": self.building.gross_roof_area_m2,
            "height_m": self.building.height_m,
            "slope_deg": self.building.slope_deg,
            "azimuth_deg": self.building.azimuth_deg,
            "obstacle_ratio": self.building.obstacle_ratio,
            "shading_factor_3d": self.building.shading_factor_3d,
            "structural_reserve_kg_m2": self.building.structural_reserve_kg_m2,
            "lst_uhi_anomaly_c": self.building.lst_uhi_anomaly_c,
            "recommended_class": self.recommended_class,
            "recommended_label_tr": self.recommended_label_tr,
            "priority_score": round(self.priority_score, 2),
            "guardrail_triggered": self.guardrail_triggered,
            "guardrail_note_tr": self.guardrail_note_tr,
            "xai_contributions_pct": self.xai_contributions_pct,
            "explanation_tr": self.explanation_tr,
            "usable_veg_area_m2": round(self.physics.usable_veg_area_m2, 1),
            "usable_pv_area_m2": round(self.physics.usable_pv_area_m2, 1),
            "installed_kwp": round(self.physics.installed_kwp, 1),
            "cell_temp_std_c": round(self.physics.cell_temp_std_c, 2),
            "cell_temp_bio_c": round(self.physics.cell_temp_bio_c, 2),
            "biosolar_temp_drop_c": round(self.physics.biosolar_temp_drop_c, 2),
            "annual_pv_std_mwh": round(self.physics.annual_pv_std_mwh, 2),
            "annual_pv_bio_mwh": round(self.physics.annual_pv_bio_mwh, 2),
            "biosolar_cooling_gain_mwh": round(self.physics.biosolar_cooling_gain_mwh, 2),
            "biosolar_cooling_gain_pct": round(self.physics.biosolar_cooling_gain_pct, 2),
            "hvac_thermal_savings_mwh_eq": round(self.physics.hvac_thermal_savings_mwh_eq, 2),
            "stormwater_retained_m3": round(self.physics.stormwater_retained_m3, 1),
            "selected_capex_tl": round(self.selected_capex_tl, 0),
            "selected_annual_mwh": round(self.selected_annual_mwh, 2),
            "selected_extra_bio_mwh": round(self.selected_extra_bio_mwh, 2),
            "selected_stormwater_m3": round(self.selected_stormwater_m3, 1),
            "selected_co2_tons": round(self.selected_co2_tons, 2),
            "selected_payback_years": round(self.selected_payback_years, 2),
            "selected_npv_tl": round(self.selected_npv_tl, 0),
            "financials": {k: asdict(v) for k, v in self.physics.financials.items()},
        }
