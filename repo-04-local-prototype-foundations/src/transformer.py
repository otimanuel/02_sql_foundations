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


def build_output_record(record: dict[str, Any], hints: dict[str, str]) -> dict[str, Any]:
    if (
        hints["storage_cost_band"] == "moderate"
        and hints["value_fit_hint"] == "high"
        and hints["trust_constraint_hint"] == "high"
    ):
        pressure_score = 4.0
        value_fit_score = 4.4
        trust_level = "High"
        interpretation = "high-pressure, high-value, trust-constrained"
        suggested_action = "optimize carefully"
        notes = "review caching, lifecycle, and access controls"
    else:
        pressure_score = 3.0
        value_fit_score = 3.0
        trust_level = "Moderate"
        interpretation = "moderate-pressure review candidate"
        suggested_action = "review"
        notes = "review lifecycle and governance fit"

    return {
        "asset_name": record["asset_name"],
        "pressure_score": pressure_score,
        "value_fit_score": value_fit_score,
        "trust_level": trust_level,
        "interpretation": interpretation,
        "suggested_action": suggested_action,
        "notes": notes,
    }


def transform_record(record: dict[str, Any]) -> dict[str, Any]:
    validate_record(record)
    normalized = normalize_record(record)
    hints = derive_hints(normalized)
    return build_output_record(normalized, hints)


def load_json_file(path: str) -> dict[str, Any]:
    with open(path, "r", encoding="utf-8") as file:
        return json.load(file)


def save_json_file(path: str, data: dict[str, Any]) -> None:
    with open(path, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=2)


def main() -> None:
    root = Path(__file__).resolve().parent.parent
    input_path = root / "data" / "sample_input.json"
    output_path = root / "output" / "sample_output.json"

    input_record = load_json_file(str(input_path))
    output_record = transform_record(input_record)
    save_json_file(str(output_path), output_record)

    print("Prototype transformation complete.")
    print(output_record)


if __name__ == "__main__":
    main()