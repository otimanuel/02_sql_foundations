import json
from pathlib import Path
from typing import Any


REQUIRED_FIELDS = {
    "asset_name",
    "estimated_size_gb",
    "retention_state",
    "sensitivity_level",
    "owner_team",
    "storage_location",
    "ai_related",
}


def validate_record(record: dict[str, Any]) -> None:
    missing_fields = REQUIRED_FIELDS - record.keys()
    if missing_fields:
        raise ValueError(f"Missing required fields: {sorted(missing_fields)}")

    if not str(record["asset_name"]).strip():
        raise ValueError("asset_name cannot be empty.")

    if not isinstance(record["estimated_size_gb"], (int, float)):
        raise ValueError("estimated_size_gb must be numeric.")

    valid_retention_states = {"hot", "warm", "archive", "delete_candidate"}
    retention_state = str(record["retention_state"]).strip().lower()
    if retention_state not in valid_retention_states:
        raise ValueError("retention_state is invalid.")

    valid_sensitivity_levels = {"internal", "confidential", "restricted"}
    sensitivity_level = str(record["sensitivity_level"]).strip().lower()
    if sensitivity_level not in valid_sensitivity_levels:
        raise ValueError("sensitivity_level is invalid.")

    if not str(record["owner_team"]).strip():
        raise ValueError("owner_team cannot be empty.")

    if not str(record["storage_location"]).strip():
        raise ValueError("storage_location cannot be empty.")

    if not isinstance(record["ai_related"], bool):
        raise ValueError("ai_related must be a boolean.")


def normalize_record(record: dict[str, Any]) -> dict[str, Any]:
    return {
        "asset_name": str(record["asset_name"]).strip(),
        "estimated_size_gb": float(record["estimated_size_gb"]),
        "retention_state": str(record["retention_state"]).strip().lower(),
        "sensitivity_level": str(record["sensitivity_level"]).strip().lower(),
        "owner_team": str(record["owner_team"]).strip().lower(),
        "storage_location": str(record["storage_location"]).strip().lower(),
        "ai_related": record["ai_related"],
    }


def derive_hints(record: dict[str, Any]) -> dict[str, str]:
    size = record["estimated_size_gb"]
    if size >= 150:
        storage_cost_band = "high"
    elif size >= 50:
        storage_cost_band = "moderate"
    else:
        storage_cost_band = "low"

    retention_review_needed = (
        "yes" if record["retention_state"] in {"warm", "delete_candidate"} else "no"
    )

    if record["sensitivity_level"] == "restricted":
        trust_constraint_hint = "critical"
    elif record["sensitivity_level"] == "confidential":
        trust_constraint_hint = "high"
    else:
        trust_constraint_hint = "moderate"

    if record["ai_related"]:
        value_fit_hint = "high"
        ai_amplification_hint = "high"
    else:
        value_fit_hint = "moderate"
        ai_amplification_hint = "low"

    return {
        "storage_cost_band": storage_cost_band,
        "retention_review_needed": retention_review_needed,
        "trust_constraint_hint": trust_constraint_hint,
        "value_fit_hint": value_fit_hint,
        "ai_amplification_hint": ai_amplification_hint,
    }


def score_record(record: dict[str, Any], hints: dict[str, str]) -> tuple[float, float, str]:
    pressure_score = 2.5
    value_fit_score = 2.5

    if hints["storage_cost_band"] == "high":
        pressure_score += 1.0
    elif hints["storage_cost_band"] == "moderate":
        pressure_score += 0.5

    if hints["retention_review_needed"] == "yes":
        pressure_score += 0.3

    if hints["ai_amplification_hint"] == "high":
        pressure_score += 1.0
        value_fit_score += 1.0

    if hints["value_fit_hint"] == "high":
        value_fit_score += 0.9
    elif hints["value_fit_hint"] == "moderate":
        value_fit_score += 0.4

    if hints["trust_constraint_hint"] == "critical":
        trust_level = "Critical"
    elif hints["trust_constraint_hint"] == "high":
        trust_level = "High"
    else:
        trust_level = "Moderate"

    return round(pressure_score, 1), round(value_fit_score, 1), trust_level


def interpret_record(
    pressure_score: float,
    value_fit_score: float,
    trust_level: str,
) -> tuple[str, str, str]:
    if pressure_score >= 3.5 and value_fit_score >= 4.0 and trust_level in {"High", "Critical"}:
        return (
            "high-pressure, high-value, trust-constrained",
            "optimize carefully",
            "review caching, lifecycle, and access controls",
        )

    if pressure_score >= 3.5 and value_fit_score < 3.5:
        return (
            "high-pressure, weaker value-fit",
            "reduce / deduplicate",
            "review lifecycle, duplication, and ownership metadata",
        )

    return (
        "moderate-pressure review candidate",
        "review",
        "review lifecycle and governance fit",
    )


def build_output_record(record: dict[str, Any], hints: dict[str, str]) -> dict[str, Any]:
    pressure_score, value_fit_score, trust_level = score_record(record, hints)
    interpretation, suggested_action, notes = interpret_record(
        pressure_score, value_fit_score, trust_level
    )

    return {
        "asset_name": record["asset_name"],
        "pressure_score": pressure_score,
        "value_fit_score": value_fit_score,
        "trust_level": trust_level,
        "interpretation": interpretation,
        "suggested_action": suggested_action,
        "notes": notes,
        "derived_hints": hints,
    }


def transform_record(record: dict[str, Any]) -> dict[str, Any]:
    validate_record(record)
    normalized = normalize_record(record)
    hints = derive_hints(normalized)
    return build_output_record(normalized, hints)


def transform_records(records: list[dict[str, Any]]) -> list[dict[str, Any]]:
    return [transform_record(record) for record in records]


def build_summary(outputs: list[dict[str, Any]]) -> dict[str, Any]:
    high_pressure_count = sum(1 for item in outputs if item["pressure_score"] >= 3.5)
    optimize_count = sum(1 for item in outputs if item["suggested_action"] == "optimize carefully")
    reduce_count = sum(1 for item in outputs if item["suggested_action"] == "reduce / deduplicate")
    review_count = sum(1 for item in outputs if item["suggested_action"] == "review")

    return {
        "records_processed": len(outputs),
        "high_pressure_records": high_pressure_count,
        "optimize_carefully_count": optimize_count,
        "reduce_deduplicate_count": reduce_count,
        "review_count": review_count,
    }


def build_comparison_view(outputs: list[dict[str, Any]]) -> list[dict[str, Any]]:
    return [
        {
            "asset_name": item["asset_name"],
            "pressure_score": item["pressure_score"],
            "value_fit_score": item["value_fit_score"],
            "trust_level": item["trust_level"],
            "suggested_action": item["suggested_action"],
        }
        for item in outputs
    ]


def build_action_summary(outputs: list[dict[str, Any]]) -> list[dict[str, Any]]:
    ranked = sorted(outputs, key=lambda item: item["pressure_score"], reverse=True)
    return [
        {
            "asset_name": item["asset_name"],
            "priority_rank": index + 1,
            "pressure_score": item["pressure_score"],
            "suggested_action": item["suggested_action"],
            "interpretation": item["interpretation"],
        }
        for index, item in enumerate(ranked)
    ]


def build_ui_payload(
    summary: dict[str, Any],
    comparison: list[dict[str, Any]],
    action_summary: list[dict[str, Any]],
    details: list[dict[str, Any]],
) -> dict[str, Any]:
    return {
        "system_title": "Technology Pressure + Value Intelligence Engine",
        "wedge_title": "AI Data Retention, Risk & Storage Pressure Diagnostic",
        "summary": summary,
        "comparison": comparison,
        "action_summary": action_summary,
        "details": details,
    }


def load_json_file(path: str) -> Any:
    with open(path, "r", encoding="utf-8") as file:
        return json.load(file)


def save_json_file(path: str, data: Any) -> None:
    with open(path, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=2)


def main() -> None:
    root = Path(__file__).resolve().parent.parent
    input_path = root / "data" / "batch_input.json"
    output_path = root / "output" / "batch_output.json"
    summary_path = root / "output" / "summary_output.json"
    comparison_path = root / "output" / "comparison_output.json"
    action_summary_path = root / "output" / "action_summary.json"
    demo_view_path = root / "output" / "demo_view.json"
    ui_payload_path = root / "output" / "ui_payload.json"

    input_records = load_json_file(str(input_path))
    output_records = transform_records(input_records)
    summary = build_summary(output_records)
    comparison = build_comparison_view(output_records)
    action_summary = build_action_summary(output_records)

    demo_view = {
        "title": "Technology Pressure + Value Demo View",
        "summary": summary,
        "comparison": comparison,
        "action_summary": action_summary,
        "details": output_records,
    }

    ui_payload = build_ui_payload(summary, comparison, action_summary, output_records)

    save_json_file(str(output_path), output_records)
    save_json_file(str(summary_path), summary)
    save_json_file(str(comparison_path), comparison)
    save_json_file(str(action_summary_path), action_summary)
    save_json_file(str(demo_view_path), demo_view)
    save_json_file(str(ui_payload_path), ui_payload)

    print("Batch prototype transformation complete.")
    print("\nSummary:")
    print(summary)
    print("\nRanked actions:")
    for row in action_summary:
        print(row)


if __name__ == "__main__":
    main()