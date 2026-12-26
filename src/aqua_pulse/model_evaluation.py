
import pandas as pd
import numpy as np
import joblib
from pathlib import Path

from sklearn.metrics import (
    accuracy_score,
    balanced_accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    roc_auc_score,
    confusion_matrix,
    classification_report
)

BASE_DIR = Path(__file__).resolve().parents[2]
DATA_DIR = BASE_DIR / "data" / "processed"
MODEL_DIR = BASE_DIR / "models"

test_df = pd.read_csv(DATA_DIR / "aquapulse_test.csv")

TARGET = "next_shortage_status"

X_test = test_df.drop(columns=[TARGET, "date"])
y_test = test_df[TARGET].astype(str)

models = {
    "Logistic Regression": MODEL_DIR / "logistic_regression_model.joblib",
    "Decision Tree": MODEL_DIR / "decision_tree_model.joblib",
    "Random Forest": MODEL_DIR / "random_forest_model.joblib",
    "XGBoost": MODEL_DIR / "xgboost_model.joblib"
}

results = []

print("=" * 70)
print("AQUAPULSE AI - COMPLETE MODEL EVALUATION")
print("=" * 70)

for model_name, model_path in models.items():

    if not model_path.exists():
        print(f"\nSkipping {model_name}: model file not found.")
        continue

    model = joblib.load(model_path)

    raw_predictions = model.predict(X_test)
    probabilities = model.predict_proba(X_test)

    classifier = model.named_steps["classifier"]
    classes = list(classifier.classes_)

    # Convert predictions into consistent text labels
    if all(isinstance(value, (int, np.integer)) for value in classes):
        predictions = pd.Series(raw_predictions).map({
            0: "Sufficient",
            1: "Shortage"
        }).to_numpy()

        shortage_index = classes.index(1)

    else:
        predictions = np.asarray(raw_predictions).astype(str)
        shortage_index = classes.index("Shortage")

    shortage_probabilities = probabilities[:, shortage_index]

    accuracy = accuracy_score(y_test, predictions)
    balanced_accuracy = balanced_accuracy_score(y_test, predictions)
    precision = precision_score(
        y_test, predictions, pos_label="Shortage", zero_division=0
    )
    recall = recall_score(
        y_test, predictions, pos_label="Shortage", zero_division=0
    )
    f1 = f1_score(
        y_test, predictions, pos_label="Shortage", zero_division=0
    )
    macro_f1 = f1_score(
        y_test, predictions, average="macro", zero_division=0
    )

    roc_auc = roc_auc_score(
        (y_test == "Shortage").astype(int),
        shortage_probabilities
    )

    print(f"\nEvaluating: {model_name}")
    print("\nMODEL PERFORMANCE:")
    print("Accuracy          :", round(accuracy, 4))
    print("Balanced Accuracy :", round(balanced_accuracy, 4))
    print("Shortage Precision:", round(precision, 4))
    print("Shortage Recall   :", round(recall, 4))
    print("Shortage F1       :", round(f1, 4))
    print("Macro F1          :", round(macro_f1, 4))
    print("ROC-AUC           :", round(roc_auc, 4))

    print("\nCONFUSION MATRIX:")
    print(confusion_matrix(
        y_test, predictions,
        labels=["Sufficient", "Shortage"]
    ))

    print("\nCLASSIFICATION REPORT:")
    print(classification_report(y_test, predictions, zero_division=0))

    results.append({
        "Model": model_name,
        "Accuracy": accuracy,
        "Balanced Accuracy": balanced_accuracy,
        "Shortage Precision": precision,
        "Shortage Recall": recall,
        "Shortage F1": f1,
        "Macro F1": macro_f1,
        "ROC AUC": roc_auc
    })

if not results:
    raise RuntimeError("No models were evaluated. Check the models folder.")

results_df = pd.DataFrame(results)

results_df = results_df.sort_values(
    by="Macro F1",
    ascending=False
).reset_index(drop=True)

print("\n" + "=" * 70)
print("FINAL MODEL COMPARISON")
print("=" * 70)

print(results_df.round(4).to_string(index=False))

best_model = results_df.iloc[0]

print("\nBEST MODEL:", best_model["Model"])
print("BEST MACRO F1:", round(best_model["Macro F1"], 4))

output_path = DATA_DIR / "model_evaluation_results.csv"
results_df.to_csv(output_path, index=False)

print("\nResults saved:", output_path)
print("\nMODEL EVALUATION COMPLETED")
