from src.transformer import transform_record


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