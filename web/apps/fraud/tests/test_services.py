import random

import pytest

from apps.fraud import services


def test_fraud_sample_is_flagged():
    sample = services.random_sample("fraud", random.Random(0))
    prediction = services.predict(sample["features"])
    assert prediction.is_fraud
    assert prediction.probability >= prediction.threshold


def test_normal_sample_is_not_flagged():
    sample = services.random_sample("normal", random.Random(0))
    prediction = services.predict(sample["features"])
    assert not prediction.is_fraud
    assert 0 <= prediction.risk_percent < 100


def test_every_sample_has_all_model_features():
    names = set(services.feature_names())
    for kind in services.SAMPLE_KINDS:
        sample = services.random_sample(kind)
        assert set(sample["features"]) == names


def test_predict_rejects_missing_features():
    with pytest.raises(ValueError, match="Amount"):
        services.predict({"V1": 0.0})


def test_random_sample_rejects_unknown_kind():
    with pytest.raises(ValueError):
        services.random_sample("other")
