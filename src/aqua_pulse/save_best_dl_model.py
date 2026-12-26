
from pathlib import Path
import joblib

ROOT = Path(__file__).resolve().parents[2]
MODEL_DIR = ROOT / "models"

source = MODEL_DIR / "ann_model.joblib"
destination = MODEL_DIR / "best_dl_model.joblib"

if not source.exists():
    raise FileNotFoundError(f"ANN model not found: {source}")

model = joblib.load(source)
joblib.dump(model, destination)

print("=" * 60)
print("AQUAPULSE AI - DEEP LEARNING MODEL SAVED")
print("=" * 60)
print("Selected deep learning model: ANN")
print("Saved location:", destination)
print("Status: SUCCESS")
