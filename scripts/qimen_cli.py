#!/usr/bin/env python3
from __future__ import annotations

import argparse
import importlib
import json
import sys
from pathlib import Path
from typing import Any

SCRIPT_DIR = Path(__file__).resolve().parent
VENDOR_DIR = SCRIPT_DIR / "kinqimen_vendor"

MAINLINE_METHODS = {"", "mainline-cn-v1", "mainline", "numerologist"}
KINQIMEN_METHODS = {
    "kinqimen-chabu": ("pan", 1),
    "chabu": ("pan", 1),
    "hour-chabu": ("pan", 1),
    "kinqimen-zhirun": ("pan", 2),
    "zhirun": ("pan", 2),
    "hour-zhirun": ("pan", 2),
    "kinqimen-minute-chabu": ("pan_minute", 1),
    "minute-chabu": ("pan_minute", 1),
    "kinqimen-minute-zhirun": ("pan_minute", 2),
    "minute-zhirun": ("pan_minute", 2),
    "kinqimen-golden-mirror": ("gpan", None),
    "golden-mirror": ("gpan", None),
    "jinhanyujing": ("gpan", None),
    "kinqimen-overall-chabu": ("overall", 1),
    "overall-chabu": ("overall", 1),
    "kinqimen-overall-zhirun": ("overall", 2),
    "overall-zhirun": ("overall", 2),
}


def json_default(value: Any) -> str:
    return str(value)


def requested_method(payload: dict[str, Any]) -> str:
    return str(payload.get("method") or payload.get("ruleset") or "mainline-cn-v1").strip()


def write_json(path: Path, payload: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, ensure_ascii=False, indent=2, default=json_default), encoding="utf-8")


def build_mainline(payload: dict[str, Any]) -> dict[str, Any]:
    mainline = importlib.import_module("mainline_qimen_cli")
    output = mainline.build_output(payload)
    output.setdefault("engine", "mainline_qimen_cli")
    return output


def load_kinqimen():
    if str(VENDOR_DIR) not in sys.path:
        sys.path.insert(0, str(VENDOR_DIR))
    module = importlib.import_module("kinqimen")
    return module.Qimen


def baseline_context(payload: dict[str, Any]) -> tuple[Any, Any, Any]:
    mainline = importlib.import_module("mainline_qimen_cli")
    normalized = mainline.normalize_input(payload)
    solar, lunar = mainline.build_solar_and_lunar(normalized)
    return mainline, normalized, (solar, lunar)


def build_kinqimen(payload: dict[str, Any], method: str) -> dict[str, Any]:
    if method not in KINQIMEN_METHODS:
        raise ValueError(f"Unsupported kinqimen method: {method}")

    _mainline, normalized, solar_lunar = baseline_context(payload)
    solar, lunar = solar_lunar

    try:
        Qimen = load_kinqimen()
    except Exception as exc:
        return {
            "error": "kinqimen engine is unavailable",
            "detail": str(exc),
            "hint": (
                "Install scripts/requirements-kinqimen.txt. On Windows, sxtwl may require "
                "Microsoft C++ Build Tools. Use method=mainline-cn-v1 if you need the light engine."
            ),
            "requested_method": method,
            "fallback_available": "mainline-cn-v1",
        }

    operation, option = KINQIMEN_METHODS[method]
    qimen = Qimen(
        normalized.solar_dt.year,
        normalized.solar_dt.month,
        normalized.solar_dt.day,
        normalized.solar_dt.hour,
        normalized.solar_dt.minute,
    )
    fn = getattr(qimen, operation)
    raw_chart = fn(option) if option is not None else fn()

    warnings = list(normalized.warnings)
    warnings.append("This result uses the vendored kinqimen engine; declare the selected method before interpretation.")
    warnings.append("Do not mix this result with mainline-cn-v1 conclusions unless comparing rule sets explicitly.")

    return {
        "engine": "kinqimen_vendor",
        "requested_method": method,
        "normalized_input": {
            "question_type": normalized.question_type,
            "question_goal": normalized.question_goal,
            "calendar_type": normalized.calendar_type,
            "ruleset": method,
            "timezone": normalized.timezone,
            "country": normalized.country,
            "city": normalized.city,
            "used_now": normalized.use_now,
            "original_time_input": normalized.original_time_input,
        },
        "calendar": {
            "solar": {"ymd_hms": solar.toYmdHms(), "timezone": normalized.timezone},
            "lunar": {
                "year": lunar.getYear(),
                "month": abs(lunar.getMonth()),
                "day": lunar.getDay(),
                "month_text": lunar.getMonthInChinese(),
                "day_text": lunar.getDayInChinese(),
                "is_leap_month": lunar.getMonth() < 0,
            },
        },
        "ganzhi": {
            "year": lunar.getYearInGanZhiExact(),
            "month": lunar.getMonthInGanZhiExact(),
            "day": lunar.getDayInGanZhiExact(),
            "time": lunar.getTimeInGanZhi(),
            "day_xun_exact": lunar.getDayXunExact(),
            "day_xunkong_exact": lunar.getDayXunKongExact(),
            "time_xun": lunar.getTimeXun(),
            "time_xunkong": lunar.getTimeXunKong(),
        },
        "ruleset": {
            "id": method,
            "engine": "kinqimen",
            "note": "Optional advanced engine for chabu, zhirun, minute qimen, golden mirror, and combined charts.",
        },
        "chart": {"raw": raw_chart},
        "warnings": warnings,
    }


def build_output(payload: dict[str, Any]) -> dict[str, Any]:
    method = requested_method(payload)
    if method in MAINLINE_METHODS:
        return build_mainline(payload)
    if method in KINQIMEN_METHODS:
        return build_kinqimen(payload, method)
    raise ValueError(f"Unsupported method/ruleset: {method}")


def main() -> int:
    parser = argparse.ArgumentParser(description="Compute a qimen chart with mainline or optional kinqimen engine.")
    parser.add_argument("--input", required=True, help="Path to input JSON")
    parser.add_argument("--output", required=True, help="Path to output JSON")
    args = parser.parse_args()

    input_path = Path(args.input)
    output_path = Path(args.output)

    try:
        payload = json.loads(input_path.read_text(encoding="utf-8-sig"))
        write_json(output_path, build_output(payload))
        return 0
    except Exception as exc:
        write_json(output_path, {"error": str(exc)})
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
