"""BioSolarTwin sıfır harici bağımlılıklı yerel HTTP & REST API sunucusu.

Kullanım:
    python -m src.server --port 8000
Tarayıcıdan http://127.0.0.1:8000 adresini açarak interaktif dijital ikiz
arayüzünü tamamen çevrimdışı (offline) çalıştırabilirsiniz.
"""

from __future__ import annotations

import argparse
import json
import mimetypes
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

from .cli import DEFAULT_INPUT, load_buildings_from_geojson
from .models import SimulationConfig
from .recommender import evaluate_all_buildings, optimize_portfolio


PROJECT_ROOT = Path(__file__).resolve().parent.parent
WEB_DIR = PROJECT_ROOT / "web"


def _parse_float(params: dict[str, list[str]], key: str, default: float, lo: float, hi: float) -> float:
    raw_list = params.get(key)
    if not raw_list:
        return default
    try:
        val = float(raw_list[0])
    except (TypeError, ValueError):
        return default
    return max(lo, min(hi, val))


def build_simulation_payload(
    budget_tl: float = 25_000_000.0,
    electricity_price: float = 4.20,
    heatwave_extra_c: float = 0.0,
) -> dict:
    loaded = load_buildings_from_geojson(DEFAULT_INPUT)
    cfg = SimulationConfig(
        electricity_price_tl_per_kwh=electricity_price,
        heatwave_extra_temp_c=heatwave_extra_c,
    )
    results = evaluate_all_buildings(loaded["buildings"], cfg)
    portfolio = optimize_portfolio(results, budget_tl)
    selected_set = set(portfolio["selected_building_ids"])

    buildings_payload = []
    for r in results:
        d = r.to_summary_dict()
        d["in_selected_portfolio"] = r.building.building_id in selected_set
        d["geometry"] = r.building.geometry
        buildings_payload.append(d)

    return {
        "is_synthetic": True,
        "dataset_notice": loaded["raw"].get("metadata", {}).get("dataset_notice", ""),
        "config": {
            "budget_tl": budget_tl,
            "electricity_price_tl_per_kwh": electricity_price,
            "heatwave_extra_temp_c": heatwave_extra_c,
        },
        "portfolio": portfolio,
        "buildings": buildings_payload,
    }


class BioSolarRequestHandler(BaseHTTPRequestHandler):
    """REST API ve statik web arayüzü sunucu işleyicisi."""

    def log_message(self, fmt: str, *args) -> None:  # noqa: D401
        return

    def _send_json(self, payload: dict, status: int = 200) -> None:
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def _serve_static(self, rel_path: str) -> None:
        clean = "index.html" if rel_path in ("", "/") else rel_path.lstrip("/")
        target = (WEB_DIR / clean).resolve()
        if not str(target).startswith(str(WEB_DIR.resolve())) or not target.is_file():
            self._send_json({"error": "Dosya bulunamadı"}, status=404)
            return

        content = target.read_bytes()
        ctype, _ = mimetypes.guess_type(str(target))
        if target.suffix == ".js":
            ctype = "application/javascript; charset=utf-8"
        elif target.suffix == ".css":
            ctype = "text/css; charset=utf-8"
        elif target.suffix == ".html":
            ctype = "text/html; charset=utf-8"

        self.send_response(200)
        self.send_header("Content-Type", ctype or "application/octet-stream")
        self.send_header("Content-Length", str(len(content)))
        self.end_headers()
        self.wfile.write(content)

    def do_GET(self) -> None:  # noqa: N802
        parsed = urlparse(self.path)
        params = parse_qs(parsed.query)

        if parsed.path == "/api/health":
            self._send_json({"status": "ok", "service": "BioSolarTwin", "offline_ready": True})
            return

        if parsed.path in ("/api/roofs", "/api/optimize"):
            budget = _parse_float(params, "budget", 25_000_000.0, 0.0, 250_000_000.0)
            elec = _parse_float(params, "electricity_price", 4.20, 1.0, 25.0)
            heat = _parse_float(params, "heatwave_extra_c", 0.0, 0.0, 6.0)
            self._send_json(build_simulation_payload(budget, elec, heat))
            return

        self._serve_static(parsed.path)


def run_server(host: str = "127.0.0.1", port: int = 8000) -> None:
    server = ThreadingHTTPServer((host, port), BioSolarRequestHandler)
    print(f"BioSolarTwin yerel sunucusu çalışıyor: http://{host}:{port}")
    print("Durdurmak için Ctrl+C tuşlarına basın.")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


def main() -> None:
    parser = argparse.ArgumentParser(description="BioSolarTwin Yerel Web & API Sunucusu")
    parser.add_argument("--host", default="127.0.0.1", help="Dinlenecek adres (varsayılan: 127.0.0.1)")
    parser.add_argument("--port", type=int, default=8000, help="Port numarası (varsayılan: 8000)")
    args = parser.parse_args()
    run_server(args.host, args.port)


if __name__ == "__main__":
    main()
