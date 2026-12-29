"""BioSolarTwin çevrimdışı (offline) toplu analiz ve raporlama CLI aracı.

Kullanım:
    python -m src.cli --budget 25000000
"""

from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path
from typing import Any, Dict, List

from .models import BuildingInput, SimulationConfig
from .recommender import evaluate_all_buildings, optimize_portfolio


PROJECT_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_INPUT = PROJECT_ROOT / "data" / "synthetic_campus_roofs.geojson"
DEFAULT_OUTPUT_DIR = PROJECT_ROOT / "outputs"


def load_buildings_from_geojson(path: Path) -> Dict[str, Any]:
    with path.open("r", encoding="utf-8") as f:
        raw = json.load(f)
    buildings = [BuildingInput.from_geojson_feature(feat) for feat in raw.get("features", [])]
    return {"raw": raw, "buildings": buildings}


def export_outputs(
    raw_geojson: Dict[str, Any],
    results: List[Any],
    portfolio: Dict[str, Any],
    output_dir: Path,
) -> None:
    output_dir.mkdir(parents=True, exist_ok=True)
    result_by_id = {r.building.building_id: r for r in results}
    selected_ids = set(portfolio["selected_building_ids"])

    # 1. Zenginleştirilmiş GeoJSON (QGIS / ArcGIS uyumlu)
    enriched_features = []
    for feat in raw_geojson.get("features", []):
        b_id = feat["properties"]["building_id"]
        rec = result_by_id[b_id]
        summary = rec.to_summary_dict()
        summary["in_selected_portfolio"] = b_id in selected_ids
        enriched_features.append(
            {
                "type": "Feature",
                "properties": summary,
                "geometry": feat["geometry"],
            }
        )

    scored_geojson = {
        "type": "FeatureCollection",
        "name": "biosolartwin_scored_roofs_synthetic",
        "metadata": raw_geojson.get("metadata", {}),
        "portfolio_summary": portfolio,
        "features": enriched_features,
    }
    with (output_dir / "scored_roofs.geojson").open("w", encoding="utf-8") as f:
        json.dump(scored_geojson, f, ensure_ascii=False, indent=2)

    # 2. Sıralı Yatırım Tablosu (CSV)
    csv_fields = [
        "rank",
        "building_id",
        "name",
        "recommended_class",
        "recommended_label_tr",
        "priority_score",
        "in_selected_portfolio",
        "selected_capex_tl",
        "selected_annual_mwh",
        "biosolar_cooling_gain_mwh",
        "biosolar_cooling_gain_pct",
        "selected_stormwater_m3",
        "selected_co2_tons",
        "selected_payback_years",
        "guardrail_triggered",
    ]
    with (output_dir / "priority_ranking.csv").open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=csv_fields)
        writer.writeheader()
        for idx, r in enumerate(results, start=1):
            writer.writerow(
                {
                    "rank": idx,
                    "building_id": r.building.building_id,
                    "name": r.building.name,
                    "recommended_class": r.recommended_class,
                    "recommended_label_tr": r.recommended_label_tr,
                    "priority_score": f"{r.priority_score:.2f}",
                    "in_selected_portfolio": r.building.building_id in selected_ids,
                    "selected_capex_tl": f"{r.selected_capex_tl:.0f}",
                    "selected_annual_mwh": f"{r.selected_annual_mwh:.2f}",
                    "biosolar_cooling_gain_mwh": f"{r.physics.biosolar_cooling_gain_mwh:.2f}",
                    "biosolar_cooling_gain_pct": f"{r.physics.biosolar_cooling_gain_pct:.2f}",
                    "selected_stormwater_m3": f"{r.selected_stormwater_m3:.1f}",
                    "selected_co2_tons": f"{r.selected_co2_tons:.2f}",
                    "selected_payback_years": f"{r.selected_payback_years:.2f}",
                    "guardrail_triggered": r.guardrail_triggered,
                }
            )

    # 3. Özet Rapor (JSON)
    report = {
        "notice": "ÖRNEK / SENTETİK DEMO ÇIKTISI — Gerçek kurum/kişi verisi içermez.",
        "portfolio": portfolio,
        "buildings": [r.to_summary_dict() for r in results],
    }
    with (output_dir / "summary_report.json").open("w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=2)


def main() -> None:
    parser = argparse.ArgumentParser(
        description="BioSolarTwin Offline 3B Biyosolar Çatı Karar Destek Analizi"
    )
    parser.add_argument("--input", type=Path, default=DEFAULT_INPUT, help="Girdi GeoJSON yolu")
    parser.add_argument(
        "--output-dir", type=Path, default=DEFAULT_OUTPUT_DIR, help="Çıktı klasörü"
    )
    parser.add_argument(
        "--budget",
        type=float,
        default=25_000_000.0,
        help="Portföy optimizasyon bütçesi (TL, varsayılan: 25.000.000 TL)",
    )
    parser.add_argument(
        "--electricity-price",
        type=float,
        default=4.20,
        help="Örnek elektrik birim fiyatı (TL/kWh)",
    )
    args = parser.parse_args()

    loaded = load_buildings_from_geojson(args.input)
    cfg = SimulationConfig(electricity_price_tl_per_kwh=args.electricity_price)
    results = evaluate_all_buildings(loaded["buildings"], cfg)
    portfolio = optimize_portfolio(results, args.budget)
    export_outputs(loaded["raw"], results, portfolio, args.output_dir)

    selected_ids = set(portfolio["selected_building_ids"])
    print("=" * 96)
    print(" BIOSOLARTWIN — 3B BİYOSOLAR ÇATI DİJİTAL İKİZ ANALİZ ÖZETİ (ÖRNEK / SENTETİK VERİ SETİ)")
    print("=" * 96)
    print(f"{'ID':<11} {'Bina Adı':<42} {'Önerilen Karar':<20} {'Skor':>6} {'MWh/yıl':>8} {'Bütçede':>8}")
    print("-" * 96)
    for r in results:
        in_port = "EVET" if r.building.building_id in selected_ids else "-"
        short_name = r.building.name[:40]
        short_cls = r.recommended_class[:18]
        print(
            f"{r.building.building_id:<11} {short_name:<42} {short_cls:<20} "
            f"{r.priority_score:>6.1f} {r.selected_annual_mwh:>8.1f} {in_port:>8}"
        )
    print("-" * 96)
    print(
        f"Bütçe Limiti        : {portfolio['budget_limit_tl']:,.0f} TL | "
        f"Kullanılan CAPEX: {portfolio['total_capex_tl']:,.0f} TL (%{portfolio['budget_utilization_pct']})"
    )
    print(
        f"Seçilen Bina Sayısı : {portfolio['selected_count']} / {portfolio['candidate_count']} uygun bina"
    )
    print(
        f"Toplam Enerji       : {portfolio['total_annual_energy_mwh']:.1f} MWh/yıl "
        f"(Biyosolar Soğutma Ek Kazancı: +{portfolio['total_biosolar_cooling_gain_mwh']:.1f} MWh/yıl)"
    )
    print(
        f"Yağmur Suyu Tutumu  : {portfolio['total_stormwater_retained_m3']:,.0f} m³/yıl | "
        f"Karbon Azaltımı: {portfolio['total_co2_abated_tons']:.1f} tCO₂e/yıl"
    )
    print(f"Çıktılar kaydedildi : {args.output_dir}")
    print("=" * 96)


if __name__ == "__main__":
    main()
