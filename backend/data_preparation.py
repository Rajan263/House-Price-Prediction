from pathlib import Path

import pandas as pd


# --------------------------------
# PROJECT PATH
# --------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = BASE_DIR / "Data" / "AmesHousing.csv"


# --------------------------------
# LOAD DATASET
# --------------------------------

if not DATA_PATH.exists():
    raise FileNotFoundError(
        f"Dataset not found: {DATA_PATH}"
    )

df = pd.read_csv(DATA_PATH)

# Remove target column
df = df.drop(columns=["saleprice"], errors="ignore")


# --------------------------------
# GENERATE DEFAULT VALUES
# --------------------------------

default_values = {}

for column in df.columns:

    if pd.api.types.is_numeric_dtype(df[column]):

        default_values[column] = df[column].median()

    else:

        mode_values = df[column].mode(dropna=True)

        if not mode_values.empty:
            default_values[column] = mode_values.iloc[0]
        else:
            default_values[column] = None


# --------------------------------
# PREPARE HOUSE DATA
# --------------------------------

def prepare_house_data(user_input, expected_features):

    # Start with dataset defaults
    house_data = default_values.copy()

    # Replace defaults with user input
    house_data.update(user_input)

    # Create DataFrame
    input_df = pd.DataFrame([house_data])

    # --------------------------------
    # FEATURE ENGINEERING
    # --------------------------------

    # 1. Total Bathrooms
    input_df["Total_Bathrooms"] = (
        input_df["full_bath"].fillna(0)
        + 0.5 * input_df["half_bath"].fillna(0)
        + input_df["bsmt_full_bath"].fillna(0)
        + 0.5 * input_df["bsmt_half_bath"].fillna(0)
    )

    # 2. Total House Area
    input_df["Total_House_Area"] = (
        input_df["gr_liv_area"].fillna(0)
        + input_df["total_bsmt_sf"].fillna(0)
    )

    # 3. House Age
    input_df["House_Age"] = (
        input_df["yr_sold"] - input_df["year_built"]
    )

    # 4. Years Since Remodel
    input_df["Years_Since_Remodel"] = (
        input_df["yr_sold"] - input_df["year_remod_add"]
    )

    # 5. Total Porch Area
    input_df["Total_Porch_Area"] = (
        input_df["open_porch_sf"].fillna(0)
        + input_df["enclosed_porch"].fillna(0)
        + input_df["3ssn_porch"].fillna(0)
        + input_df["screen_porch"].fillna(0)
    )

    # 6. Total Finished Basement Area
    input_df["Total_Finished_Bsmt_Area"] = (
        input_df["bsmtfin_sf_1"].fillna(0)
        + input_df["bsmtfin_sf_2"].fillna(0)
    )

    # 7. Garage Availability
    input_df["Has_Garage"] = (
        input_df["garage_area"].fillna(0) > 0
    ).astype(int)

    # 8. Pool Availability
    input_df["Has_Pool"] = (
        input_df["pool_area"].fillna(0) > 0
    ).astype(int)

    # --------------------------------
    # MATCH MODEL INPUT FEATURES
    # --------------------------------

    missing_features = [
        feature
        for feature in expected_features
        if feature not in input_df.columns
    ]

    if missing_features:
        raise ValueError(
            f"Missing model features: {missing_features}"
        )

    # Preserve exact training feature order
    input_df = input_df.reindex(
        columns=expected_features
    )

    return input_df