"""Biznes məntiqi: modelin yüklənməsi, proqnoz və nümunə əməliyyatlar."""

import json
import random
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path

import joblib
import pandas as pd
from django.conf import settings

SAMPLE_KINDS = ("normal", "fraud")


@dataclass(frozen=True)
class Prediction:
    probability: float
    threshold: float
    is_fraud: bool
    model_name: str

    @property
    def risk_percent(self) -> float:
        return round(self.probability * 100, 1)

    @property
    def threshold_percent(self) -> float:
        return round(self.threshold * 100, 1)


@lru_cache(maxsize=1)
def load_bundle() -> dict:
    """Notebook-un saxladığı modeli (pipeline + threshold + sütunlar) yükləyir."""
    return joblib.load(settings.FRAUD_MODEL_PATH)


def feature_names() -> list[str]:
    return list(load_bundle()["columns"])


def predict(features: dict[str, float]) -> Prediction:
    bundle = load_bundle()
    columns = bundle["columns"]
    missing = [c for c in columns if c not in features]
    if missing:
        raise ValueError(f"Çatışmayan xüsusiyyətlər: {', '.join(missing)}")

    row = pd.DataFrame([[features[c] for c in columns]], columns=columns)
    probability = float(bundle["pipeline"].predict_proba(row)[0, 1])
    threshold = float(bundle["threshold"])
    return Prediction(
        probability=probability,
        threshold=threshold,
        is_fraud=probability >= threshold,
        model_name=bundle["model_name"],
    )


@lru_cache(maxsize=1)
def _load_samples() -> list[dict]:
    path = Path(settings.FRAUD_SAMPLES_PATH)
    return json.loads(path.read_text(encoding="utf-8"))


def random_sample(kind: str, rng: random.Random | None = None) -> dict:
    """Test datasından təsadüfi real əməliyyat qaytarır: {"kind", "features"}."""
    if kind not in SAMPLE_KINDS:
        raise ValueError(f"Naməlum nümunə növü: {kind}")
    candidates = [s for s in _load_samples() if s["kind"] == kind]
    return (rng or random).choice(candidates)


def known_kind(features: dict[str, float]) -> str | None:
    """Real etiketi yalnız dəyərlər nümunə ilə tam eynidirsə qaytarır."""
    for sample in _load_samples():
        if sample["features"] == features:
            return sample["kind"]
    return None
