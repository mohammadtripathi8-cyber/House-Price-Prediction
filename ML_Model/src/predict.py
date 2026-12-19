from pathlib import Path
import pickle
import pandas as pd

base_dir = Path(__file__).resolve().parent.parent
model_path = base_dir / "src" / "gbr.pkl"
test_path = base_dir / "data_set" / "test.csv"

with open(model_path, "rb") as f:
	model = pickle.load(f)
test_df = pd.read_csv(test_path)

# Drop Id if present and matches training feature schema
features = test_df.drop(columns=["Id"], errors="ignore")
preds = model.predict(features)

print("=== House Price Prediction Output ===")
print(f"Rows scored: {len(test_df)}")
print("Sample predictions:", preds[:10].round(2).tolist())
