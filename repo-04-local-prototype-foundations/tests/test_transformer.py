from src.transformer import build_summary, transform_record


def test_transform_record_returns_expected_keys() -> None:
    record = {
        "asset_name": " AIEmbeddingStore ",
        "estimated_size_gb": 95,
        "retention_state": "HOT",
        "sensitivity_level": "Confidential",
        "owner_team": "AIPlatform",
        "storage_location": "VectorDB_01",
        "ai_related": True,
    }

    result = transform_record(record)

    expected_keys = {
        "asset_name",
        "pressure_score",
        "value_fit_score",
        "trust_level",
        "interpretation",
        "suggested_action",
        "notes",
        "derived_hints",
    }

    assert expected_keys.issubset(result.keys())
    assert result["asset_name"] == "AIEmbeddingStore"


def test_build_summary_counts_records() -> None:
    outputs = [
        {
            "asset_name": "AIEmbeddingStore",
            "pressure_score": 4.0,
            "suggested_action": "optimize carefully",
        },
        {
            "asset_name": "LegacyExports",
            "pressure_score": 3.8,
            "suggested_action": "reduce / deduplicate",
        },
    ]

    summary = build_summary(outputs)

    assert summary["records_processed"] == 2
    assert summary["high_pressure_records"] == 2
    assert summary["optimize_carefully_count"] == 1
    assert summary["reduce_deduplicate_count"] == 1