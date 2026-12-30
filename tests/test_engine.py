"""BioSolarTwin fizik motoru, XAI güvenlik kilitleri ve portföy optimizasyonu testleri."""

from __future__ import annotations

import unittest

from src.cli import DEFAULT_INPUT, load_buildings_from_geojson
from src.models import (
    CLASS_BIOSOLAR,
    CLASS_GREEN_ROOF,
    CLASS_NOT_SUITABLE,
    CLASS_STANDARD_PV,
    BuildingInput,
    SimulationConfig,
)
from src.physics import simulate_building_physics
from src.recommender import evaluate_all_buildings, evaluate_building, optimize_portfolio
from src.server import build_simulation_payload


class BioSolarTwinEngineTests(unittest.TestCase):
    def setUp(self) -> None:
        self.loaded = load_buildings_from_geojson(DEFAULT_INPUT)
        self.buildings = self.loaded["buildings"]
        self.by_id = {b.building_id: b for b in self.buildings}

    def test_synthetic_dataset_loads_cleanly(self) -> None:
        self.assertEqual(len(self.buildings), 14)
        self.assertTrue(all(b.is_synthetic for b in self.buildings))

    def test_biosolar_cooling_increases_pv_output(self) -> None:
        dc = self.by_id["SYN-BLD-01"]
        phys = simulate_building_physics(dc, SimulationConfig())
        self.assertLess(phys.cell_temp_bio_c, phys.cell_temp_std_c)
        self.assertGreater(phys.biosolar_temp_drop_c, 4.5)
        self.assertGreater(phys.annual_pv_bio_mwh, phys.annual_pv_std_mwh)
        self.assertGreater(phys.biosolar_cooling_gain_pct, 3.0)
        self.assertGreater(phys.stormwater_retained_m3, 1000.0)

    def test_structural_guardrail_routes_light_warehouse_to_standard_pv(self) -> None:
        warehouse = self.by_id["SYN-BLD-06"]  # 55 kg/m2 < 110 kg/m2
        rec = evaluate_building(warehouse)
        self.assertTrue(rec.guardrail_triggered)
        self.assertEqual(rec.recommended_class, CLASS_STANDARD_PV)

    def test_high_shade_strong_roof_routes_to_green_roof(self) -> None:
        shaded = self.by_id["SYN-BLD-09"]  # shade=0.39, structural=165 kg/m2
        rec = evaluate_building(shaded)
        self.assertEqual(rec.recommended_class, CLASS_GREEN_ROOF)
        self.assertGreater(rec.selected_stormwater_m3, 500.0)

    def test_heritage_steep_weak_roof_rejected_safely(self) -> None:
        heritage = self.by_id["SYN-BLD-12"]  # slope=39.5, structural=22 kg/m2
        rec = evaluate_building(heritage)
        self.assertEqual(rec.recommended_class, CLASS_NOT_SUITABLE)
        self.assertEqual(rec.selected_capex_tl, 0.0)

    def test_all_four_classes_represented_and_xai_sums_to_100(self) -> None:
        results = evaluate_all_buildings(self.buildings)
        classes = {r.recommended_class for r in results}
        self.assertEqual(
            classes,
            {CLASS_BIOSOLAR, CLASS_STANDARD_PV, CLASS_GREEN_ROOF, CLASS_NOT_SUITABLE},
        )
        for r in results:
            total_pct = sum(r.xai_contributions_pct.values())
            self.assertAlmostEqual(total_pct, 100.0, delta=0.5)

    def test_portfolio_optimizer_respects_budget_cap(self) -> None:
        results = evaluate_all_buildings(self.buildings)
        budget = 18_000_000.0
        plan = optimize_portfolio(results, budget)
        self.assertLessEqual(plan["total_capex_tl"], budget)
        self.assertGreater(plan["selected_count"], 0)
        self.assertNotIn("SYN-BLD-12", plan["selected_building_ids"])
        self.assertNotIn("SYN-BLD-13", plan["selected_building_ids"])

    def test_server_payload_builder_offline(self) -> None:
        payload = build_simulation_payload(budget_tl=25_000_000.0, heatwave_extra_c=2.0)
        self.assertTrue(payload["is_synthetic"])
        self.assertEqual(len(payload["buildings"]), 14)
        self.assertLessEqual(payload["portfolio"]["total_capex_tl"], 25_000_000.0)

    def test_http_server_endpoints_end_to_end(self) -> None:
        import json
        import threading
        import urllib.request
        from http.server import ThreadingHTTPServer
        from src.server import BioSolarRequestHandler

        server = ThreadingHTTPServer(("127.0.0.1", 0), BioSolarRequestHandler)
        port = server.server_address[1]
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
        try:
            with opener.open(f"http://127.0.0.1:{port}/api/health", timeout=5) as r:
                health = json.loads(r.read().decode("utf-8"))
                self.assertEqual(health["status"], "ok")
            with opener.open(
                f"http://127.0.0.1:{port}/api/optimize?budget=20000000", timeout=5
            ) as r:
                opt = json.loads(r.read().decode("utf-8"))
                self.assertLessEqual(opt["portfolio"]["total_capex_tl"], 20_000_000.0)
            with opener.open(f"http://127.0.0.1:{port}/", timeout=5) as r:
                html = r.read().decode("utf-8")
                self.assertIn("BioSolarTwin", html)
        finally:
            server.shutdown()
            server.server_close()


if __name__ == "__main__":
    unittest.main()
