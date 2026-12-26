from pathlib import Path
import pandas as pd
import joblib

ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = ROOT / "data" / "processed"
MODEL_DIR = ROOT / "models"

test_df = pd.read_csv(DATA_DIR / "aquapulse_test.csv")

X_test = test_df.drop(
    columns=["next_shortage_status", "date"]
)

model = joblib.load(MODEL_DIR / "best_model.joblib")

probabilities = model.predict_proba(X_test)[:, 1]

risk_df = pd.DataFrame({
    "date": test_df["date"],
    "shortage_probability": probabilities
})

def classify_risk(probability):
    if probability < 0.30:
        return "Low"
    elif probability < 0.70:
        return "Medium"
    else:
        return "High"

risk_df["risk_level"] = risk_df["shortage_probability"].apply(
    classify_risk
)

output_path = DATA_DIR / "shortage_risk_predictions.csv"
risk_df.to_csv(output_path, index=False)

print("=" * 60)
print("AQUAPULSE AI - SHORTAGE RISK CLASSIFICATION")
print("=" * 60)

print("\nRISK DISTRIBUTION:")
print(risk_df["risk_level"].value_counts())

print("\nRISK PERCENTAGES:")
print(
    (risk_df["risk_level"].value_counts(normalize=True) * 100).round(2)
)

print("\nAVERAGE SHORTAGE PROBABILITY:")
print(round(risk_df["shortage_probability"].mean(), 4))

print("\nSAMPLE PREDICTIONS:")
print(risk_df.head(10).to_string(index=False))

print("\nResults saved:", output_path)
print("\nSHORTAGE RISK CLASSIFICATION COMPLETED")