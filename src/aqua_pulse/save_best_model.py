
from pathlib import Path
import joblib

ROOT = Path(__file__).resolve().parents[2]
MODEL_DIR = ROOT / "models"

source = MODEL_DIR / "xgboost_model.joblib"
destination = MODEL_DIR / "best_model.joblib"

if not source.exists():
    raise FileNotFoundError(f"Model not found: {source}")

model = joblib.load(source)
joblib.dump(model, destination)

print("=" * 55)
print("AQUAPULSE AI - BEST MODEL SAVED")
print("=" * 55)
print("Selected model: XGBoost")
print("Saved location:", destination)
print("Status: SUCCESS")
