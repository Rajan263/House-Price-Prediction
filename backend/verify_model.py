from pathlib import Path
import json
import joblib
import sklearn

# Get project root directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Model and metadata paths
MODEL_PATH = BASE_DIR / "Models" / "house_price_model.joblib"
METADATA_PATH = BASE_DIR / "Models" / "model_metadata.json"

print("=" * 50)
print("HOUSE PRICE PREDICTION - MODEL VERIFICATION")
print("=" * 50)

# Check whether model exists
if not MODEL_PATH.exists():
    raise FileNotFoundError(
        f"Model file not found: {MODEL_PATH}"
    )

# Load saved model
model = joblib.load(MODEL_PATH)

print("\n1. MODEL LOADED SUCCESSFULLY")
print("Model type:", type(model).__name__)

# Check pipeline
if not hasattr(model, "named_steps"):
    raise ValueError("Saved model is not a Pipeline.")

print("\n2. PIPELINE STEPS")
print(list(model.named_steps.keys()))

if "preprocessor" not in model.named_steps:
    raise ValueError("Preprocessor not found in pipeline.")

if "model" not in model.named_steps:
    raise ValueError("Final estimator not found in pipeline.")

preprocessor = model.named_steps["preprocessor"]
estimator = model.named_steps["model"]

print("\n3. FINAL ML ALGORITHM")
print(type(estimator).__name__)

# Get expected input features
features = getattr(model, "feature_names_in_", None)

if features is None:
    features = getattr(preprocessor, "feature_names_in_", None)

if features is not None:

    features = list(features)

    print("\n4. EXPECTED INPUT FEATURES")
    print("Total features:", len(features))

    for feature in features:
        print("-", feature)

    print("\n5. IDENTIFIER COLUMN CHECK")

    print("order included:", "order" in features)
    print("pid included:", "pid" in features)

else:
    print("\nCould not automatically retrieve input features.")

# Check transformed features
try:
    transformed_features = preprocessor.get_feature_names_out()

    print("\n6. TRANSFORMED FEATURES")
    print("Total transformed features:", len(transformed_features))

except Exception as error:
    print("\nCould not retrieve transformed features:", error)

# Display model metadata
print("\n7. MODEL METADATA")

if METADATA_PATH.exists():

    with open(METADATA_PATH, "r") as file:
        metadata = json.load(file)

    print(json.dumps(metadata, indent=4))

else:
    print("Metadata file not found.")

# Display installed sklearn version
print("\n8. LIBRARY VERSION")
print("Scikit-learn:", sklearn.__version__)

print("\n" + "=" * 50)
print("MODEL VERIFICATION COMPLETED")
print("=" * 50)