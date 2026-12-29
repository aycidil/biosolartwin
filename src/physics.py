"""BioSolarTwin fiziksel hesaplama motoru.

3B çatı geometrisi (eğim, bakı, engel, gölge), uydu yüzey sıcaklığı (LST UHI),
biyosolar evapotranspirasyon soğutması, yağmur suyu tutumu ve tekno-ekonomik
NPV hesaplamalarını içerir.
"""

from __future__ import annotations

import math
from typing import Dict

from .models import (
    CLASS_BIOSOLAR,
    CLASS_GREEN_ROOF,
    CLASS_STANDARD_PV,
    BuildingInput,
    OptionFinancials,
    PhysicsResult,
    SimulationConfig,
)


def compute_tilt_azimuth_factor(slope_deg: float, azimuth_deg: float) -> float:
    """Çatı eğimi ve güney (180°) azimut sapmasına göre ışınım çarpanını hesaplar.

    Düz çatılarda (< 8°) paneller optimum güney açılı sehpalarla yerleştirildiği
    için azimut kaybı minimize edilir. Eğimli çatılarda çatı düzlemi takip edilir.
    """
    if slope_deg <= 8.0:
        return 0.99

    south_deviation_rad = math.radians(abs(azimuth_deg - 180.0))
    orientation_factor = 0.84 + 0.16 * math.cos(south_deviation_rad)
    # İstanbul enlemi (~41°K) için ~28-32° eğim optimuma yakındır
    tilt_penalty = max(0.65, 1.0 - 0.00028 * ((slope_deg - 28.0) ** 2))
    return max(0.55, min(1.03, orientation_factor * tilt_penalty))


def _compute_npv(capex: float, annual_cashflow: float, rate: float, years: int) -> float:
    if capex <= 0.0:
        return 0.0
    if rate <= 0.0:
        return annual_cashflow * years - capex
    pv_annuity = annual_cashflow * ((1.0 - (1.0 + rate) ** (-years)) / rate)
    return pv_annuity - capex


def _make_option_financials(
    option_code: str,
    capex_tl: float,
    gross_annual_benefit_tl: float,
    config: SimulationConfig,
) -> OptionFinancials:
    annual_opex_tl = capex_tl * config.annual_opex_ratio
    net_annual = max(0.0, gross_annual_benefit_tl - annual_opex_tl)
    payback = (capex_tl / net_annual) if net_annual > 1.0 else 99.0
    npv = _compute_npv(capex_tl, net_annual, config.discount_rate, config.project_lifetime_years)
    return OptionFinancials(
        option_code=option_code,
        capex_tl=round(capex_tl, 2),
        annual_net_benefit_tl=round(net_annual, 2),
        simple_payback_years=round(min(payback, 99.0), 2),
        npv_20yr_tl=round(npv, 2),
    )


def simulate_building_physics(
    building: BuildingInput,
    config: SimulationConfig | None = None,
) -> PhysicsResult:
    """Tekil bir bina çatısı için Standart GES, Biyosolar ve Yeşil Çatı fiziğini çözer."""
    cfg = config or SimulationConfig()

    # 1. 3B kullanılabilir çatı alanları (engel ve gölge düzeltmeli)
    obstacle_clamped = min(max(building.obstacle_ratio, 0.0), 0.85)
    shade_clamped = min(max(building.shading_factor_3d, 0.0), 0.90)

    usable_veg_area_m2 = building.gross_roof_area_m2 * (1.0 - obstacle_clamped)
    # Düz çatılarda sıra arası gölge boşluğu nedeniyle yerleşim oranı ~0.70, eğimli çatıda ~0.76
    packing_factor = 0.70 if building.slope_deg <= 8.0 else 0.76
    usable_pv_area_m2 = usable_veg_area_m2 * packing_factor * max(0.35, 1.0 - 0.45 * shade_clamped)
    installed_kwp = usable_pv_area_m2 * cfg.pv_efficiency_stc

    # 2. Düzlem içi efektif güneş ışınımı (kWh/m²/yıl)
    tilt_az_factor = compute_tilt_azimuth_factor(building.slope_deg, building.azimuth_deg)
    effective_irradiance_kwh_m2 = cfg.annual_ghi_kwh_m2 * tilt_az_factor * (1.0 - shade_clamped)

    # 3. PV hücre sıcaklığı: Çıplak/koyu çatı vs. Biyosolar evapotranspirasyon soğutmalı çatı
    noct_rise_c = ((cfg.pv_noct_c - 20.0) / 800.0) * cfg.effective_irradiance_w_m2
    low_albedo_heat_bonus = max(0.0, (0.25 - building.albedo) * 11.0)
    cell_temp_std_c = (
        cfg.ambient_daytime_temp_c
        + cfg.heatwave_extra_temp_c
        + building.lst_uhi_anomaly_c
        + low_albedo_heat_bonus
        + noct_rise_c
    )

    # Sedum evapotranspirasyon + yaprak albedosu (~0.26) ile panel altı mikro-iklim soğutması
    biosolar_temp_drop_c = min(
        8.6,
        max(4.6, 3.8 + 0.42 * building.lst_uhi_anomaly_c + 0.55 * low_albedo_heat_bonus),
    )
    cell_temp_bio_c = cell_temp_std_c - biosolar_temp_drop_c

    # 4. Sıcaklık düzeltmeli yıllık elektrik üretimi (MWh/yıl)
    derating_std = max(0.68, 1.0 + cfg.pv_temp_coeff_per_c * max(0.0, cell_temp_std_c - 25.0))
    derating_bio = max(0.72, 1.0 + cfg.pv_temp_coeff_per_c * max(0.0, cell_temp_bio_c - 25.0))

    ideal_kwh = usable_pv_area_m2 * effective_irradiance_kwh_m2 * cfg.pv_efficiency_stc * cfg.pv_base_pr
    annual_pv_std_mwh = (ideal_kwh * derating_std) / 1000.0
    annual_pv_bio_mwh = (ideal_kwh * derating_bio) / 1000.0

    biosolar_cooling_gain_mwh = max(0.0, annual_pv_bio_mwh - annual_pv_std_mwh)
    biosolar_cooling_gain_pct = (
        (biosolar_cooling_gain_mwh / annual_pv_std_mwh) * 100.0 if annual_pv_std_mwh > 0 else 0.0
    )

    # 5. Bina HVAC yalıtım/soğutma tasarrufu ve yağmur suyu tutumu
    # Ekstansif yeşil çatı katmanı yaz soğutma ve kış ısıtma yükünü m² başına düşürür
    specific_hvac_kwh_m2 = (
        5.5
        * building.cooling_demand_intensity
        * (0.75 + 0.08 * (building.lst_uhi_anomaly_c + cfg.heatwave_extra_temp_c))
    )
    hvac_thermal_savings_mwh_eq = (usable_veg_area_m2 * specific_hvac_kwh_m2) / 1000.0

    precip_m = cfg.annual_precip_mm / 1000.0
    stormwater_retained_m3 = usable_veg_area_m2 * precip_m * (
        cfg.runoff_coeff_bare - cfg.runoff_coeff_biosolar
    )

    # 6. Yıllık karbon azaltımı (tCO₂e/yıl)
    veg_seq_tons = usable_veg_area_m2 * cfg.veg_carbon_seq_t_per_m2_yr
    co2_abated_std_tons = annual_pv_std_mwh * cfg.grid_emission_factor_t_per_mwh
    co2_abated_green_tons = (
        hvac_thermal_savings_mwh_eq * cfg.grid_emission_factor_t_per_mwh + veg_seq_tons
    )
    co2_abated_bio_tons = (
        (annual_pv_bio_mwh + hvac_thermal_savings_mwh_eq) * cfg.grid_emission_factor_t_per_mwh
        + veg_seq_tons
    )

    # 7. Tekno-ekonomik karşılaştırma (3 müdahale seçeneği)
    pv_capex = installed_kwp * cfg.pv_capex_tl_per_kwp
    green_capex = usable_veg_area_m2 * cfg.green_substrate_capex_tl_per_m2
    # Biyosolar balastlı entegre montajda membran delinmez, ortak kurulum sinerjisi (%6) oluşur
    biosolar_capex = (pv_capex + green_capex) * 0.94

    price_mwh = cfg.electricity_price_tl_per_kwh * 1000.0
    membrane_life_extension_tl = usable_veg_area_m2 * 42.0
    stormwater_value_tl = (
        stormwater_retained_m3 * cfg.stormwater_benefit_tl_per_m3 * building.stormwater_zone_weight
    )

    benefit_std_tl = annual_pv_std_mwh * price_mwh
    benefit_green_tl = (
        hvac_thermal_savings_mwh_eq * price_mwh + stormwater_value_tl + membrane_life_extension_tl
    )
    benefit_bio_tl = (
        (annual_pv_bio_mwh + hvac_thermal_savings_mwh_eq) * price_mwh
        + stormwater_value_tl
        + membrane_life_extension_tl
    )

    financials: Dict[str, OptionFinancials] = {
        CLASS_STANDARD_PV: _make_option_financials(CLASS_STANDARD_PV, pv_capex, benefit_std_tl, cfg),
        CLASS_GREEN_ROOF: _make_option_financials(
            CLASS_GREEN_ROOF, green_capex, benefit_green_tl, cfg
        ),
        CLASS_BIOSOLAR: _make_option_financials(CLASS_BIOSOLAR, biosolar_capex, benefit_bio_tl, cfg),
    }

    return PhysicsResult(
        usable_veg_area_m2=usable_veg_area_m2,
        usable_pv_area_m2=usable_pv_area_m2,
        installed_kwp=installed_kwp,
        effective_irradiance_kwh_m2=effective_irradiance_kwh_m2,
        cell_temp_std_c=cell_temp_std_c,
        cell_temp_bio_c=cell_temp_bio_c,
        biosolar_temp_drop_c=biosolar_temp_drop_c,
        annual_pv_std_mwh=annual_pv_std_mwh,
        annual_pv_bio_mwh=annual_pv_bio_mwh,
        biosolar_cooling_gain_mwh=biosolar_cooling_gain_mwh,
        biosolar_cooling_gain_pct=biosolar_cooling_gain_pct,
        hvac_thermal_savings_mwh_eq=hvac_thermal_savings_mwh_eq,
        stormwater_retained_m3=stormwater_retained_m3,
        co2_abated_std_tons=co2_abated_std_tons,
        co2_abated_bio_tons=co2_abated_bio_tons,
        co2_abated_green_tons=co2_abated_green_tons,
        financials=financials,
    )
