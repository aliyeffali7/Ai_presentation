"""Demo üçün test datasından real nümunə əməliyyatlar çıxarır.

Notebook-dakı bölgünü (eyni random_state) təkrarlayır, yəni nümunələr modelin
öyrənmədiyi test hissəsindəndir.

İstifadə (layihənin kök qovluğundan):
    python scripts/make_samples.py
"""

import json
from pathlib import Path

import joblib
import pandas as pd
from sklearn.model_selection import train_test_split

RANDOM_STATE = 42
ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = ROOT / "data" / "creditcard.csv"
MODEL_PATH = ROOT / "models" / "fraud_model.joblib"
OUT_PATH = ROOT / "web" / "apps" / "fraud" / "data" / "samples.json"
RANGES_PATH = OUT_PATH.with_name("typical_ranges.json")
PER_KIND = 8


def main():
    df = pd.read_csv(DATA_PATH).drop_duplicates().reset_index(drop=True)
    df["Hour"] = (df["Time"] // 3600) % 24
    df = df.drop(columns="Time")
    X, y = df.drop(columns="Class"), df["Class"]

    X_train, X_tmp, y_train, y_tmp = train_test_split(
        X, y, test_size=0.30, stratify=y, random_state=RANDOM_STATE
    )
    _, X_test, _, y_test = train_test_split(
        X_tmp, y_tmp, test_size=0.50, stratify=y_tmp, random_state=RANDOM_STATE
    )

    bundle = joblib.load(MODEL_PATH)
    columns = bundle["columns"]
    proba = bundle["pipeline"].predict_proba(X_test[columns])[:, 1]
    flagged = proba >= bundle["threshold"]

    # Demo üçün model düz qərar verdiyi nümunələri götürürük
    fraud = X_test[(y_test == 1).to_numpy() & flagged].head(PER_KIND)
    normal = X_test[(y_test == 0).to_numpy() & ~flagged].sample(
        PER_KIND, random_state=RANDOM_STATE
    )

    samples = []
    for kind, part in [("fraud", fraud), ("normal", normal)]:
        for _, row in part[columns].iterrows():
            samples.append(
                {
                    "kind": kind,
                    "features": {c: round(float(v), 6) for c, v in row.items()},
                }
            )

    # Normal əməliyyatların 90%-nin düşdüyü aralıq (yalnız train hissəsindən)
    quantiles = X_train.loc[y_train == 0, columns].quantile([0.05, 0.95])
    ranges = {c: [round(float(v), 2) for v in quantiles[c]] for c in columns}
    RANGES_PATH.write_text(json.dumps(ranges, indent=1), encoding="utf-8")

    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUT_PATH.write_text(json.dumps(samples, indent=1), encoding="utf-8")
    print(f"{len(fraud)} saxta, {len(normal)} normal nümunə → {OUT_PATH}")


if __name__ == "__main__":
    main()
