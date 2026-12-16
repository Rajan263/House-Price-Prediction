# House Price Prediction

An end-to-end Machine Learning portfolio project that estimates residential sale prices using the Ames Housing dataset. It includes model development, a FastAPI prediction API, a Streamlit user interface, and Docker-based deployment.

> **Status:** FastAPI and Streamlit have been containerized and run together using Docker Compose.

## Application Screenshots

### Property input form

![Property input form](screenshots/screenshotsproperty-input-form.png)

### Prediction result

![Prediction result](screenshots/screenshotsprediction-result.png)

## Project Overview

The Streamlit application collects selected property details and sends them to a FastAPI endpoint. The backend prepares the input in the format expected by the saved preprocessing-and-model pipeline, then returns an estimated sale price from an XGBoost regression model.

### Features

- Exploratory Data Analysis (EDA)
- Missing-value handling and preprocessing
- Numerical and categorical preprocessing pipelines
- Feature engineering
- Regression model comparison and hyperparameter tuning
- XGBoost regression model
- Model persistence with Joblib
- FastAPI REST API
- Streamlit frontend
- Dockerfiles and Docker Compose orchestration

## Machine Learning Workflow

1. **Data loading:** Load the Ames Housing dataset.
2. **EDA:** Explore distributions, relationships, missing values and the `SalePrice` target.
3. **Preprocessing:** Impute missing numerical values with the median and categorical values with the most frequent category.
4. **Encoding and scaling:** Use `StandardScaler` for numerical features and `OneHotEncoder(handle_unknown="ignore")` for categorical features in a `ColumnTransformer`.
5. **Feature engineering:** Create:
   - `Total_Bathrooms`
   - `Total_House_Area`
   - `House_Age`
   - `Years_Since_Remodel`
   - `Total_Porch_Area`
   - `Total_Finished_Bsmt_Area`
   - `Has_Garage`
   - `Has_Pool`
6. **Model training:** Compare regression algorithms and tune the selected model.
7. **Evaluation:** Evaluate using MAE, RMSE and R².
8. **Model persistence:** Save the fitted preprocessing-and-model pipeline with Joblib.
9. **Deployment:** Load the pipeline in FastAPI and connect it to Streamlit.

## Model Performance

The saved model metadata records these evaluation results:

| Metric | Recorded value |
|---|---:|
| Algorithm | XGBoost Regressor |
| MAE | 12,742.32 |
| RMSE | 21,491.55 |
| R² | 0.9424 |

The Ames Housing target is denominated in US dollars, so the application displays predictions in USD. These are the recorded project evaluation metrics, not a guarantee of accuracy on new properties.

## Technology Stack

| Area | Technologies |
|---|---|
| Language | Python |
| Data analysis | Pandas, NumPy |
| Machine Learning | Scikit-learn, XGBoost |
| Model persistence | Joblib |
| Backend | FastAPI, Uvicorn, Pydantic |
| Frontend | Streamlit, Requests |
| Containers | Docker, Docker Compose |
| Development | Jupyter Notebook, VS Code |

## Project Structure

```text
HOUSE-PRICE-PREDICTION/
├── Data/
│   └── AmesHousing.csv
├── Models/
│   ├── house_price_model.joblib
│   └── model_metadata.json
├── Notebook/
│   └── house_price_prediction.ipynb
├── backend/
│   ├── Dockerfile
│   ├── app.py
│   ├── schemas.py
│   ├── data_preparation.py
│   └── verify_model.py
├── frontend/
│   ├── Dockerfile
│   └── app.py
├── screenshots/
│   ├── property-input-form.png
│   └── prediction-result.png
├── requirements.txt
├── docker-compose.yml
├── .dockerignore
├── .gitignore
└── README.md
```

## API Documentation

The backend uses FastAPI.

When running locally:
- API base URL: `http://localhost:8000`
- Interactive Swagger documentation: `http://localhost:8000/docs`

### Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | API welcome/status response |
| GET | `/health` | Backend and model health check |
| POST | `/predict` | Predict an estimated house sale price |

### Example request

```json
{
  "neighborhood": "NAmes",
  "ms_zoning": "RL",
  "overall_qual": 5,
  "overall_cond": 5,
  "lot_area": 8000,
  "gr_liv_area": 1500,
  "total_bsmt_sf": 800,
  "bedroom_abvgr": 3,
  "full_bath": 2,
  "half_bath": 1,
  "year_built": 2000,
  "year_remod_add": 2005,
  "garage_cars": 2,
  "garage_area": 400,
  "fireplaces": 0,
  "pool_area": 0,
  "mo_sold": 6,
  "yr_sold": 2010
}
```

### Example response

```json
{
  "success": true,
  "predicted_house_price": 165819.91,
  "currency": "USD",
  "algorithm": "XGBoost"
}
```

This is an example response observed during project testing. Predictions depend on the request data and backend input preparation.

## Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/House-Price-Prediction.git
cd House-Price-Prediction
```

Replace `YOUR-USERNAME` with your GitHub username.

### 2. Create and activate a virtual environment

Windows PowerShell:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Start the FastAPI backend

From the project root:

```powershell
python -m uvicorn backend.app:app --reload
```

### 5. Start the Streamlit frontend

Open a second terminal, activate the virtual environment, and run:

```powershell
streamlit run frontend/app.py
```

Open `http://localhost:8501`.

## Run with Docker Compose

Make sure Docker Desktop is running. From the project root:

```bash
docker compose up --build
```

Open:
- Streamlit frontend: `http://localhost:8501`
- FastAPI API: `http://localhost:8000`
- Swagger documentation: `http://localhost:8000/docs`

Useful commands:

```bash
# Start in background
docker compose up -d --build

# Check container status
docker compose ps

# View logs
docker compose logs -f

# Stop and remove containers and Compose network
docker compose down
```

## Important Notes and Limitations

- This is an educational and portfolio demonstration, not a professional property valuation service.
- The Ames Housing dataset describes a historical US housing market. Outputs are in USD and should not be treated as current market prices in other locations.
- The current UI exposes only a subset of the model's input features. The backend fills other required fields using dataset-derived default values. Therefore, predictions are not based solely on the fields entered by the user.
- The current saved model includes source dataset identifier columns `order` and `pid`. Review and remove these columns in a future model iteration, then retrain and reevaluate before making claims about generalization to unseen properties.
- Check the dataset's terms and file size before committing the CSV or model artifact to a public repository. If either should not be redistributed or exceeds GitHub's standard file limit, document how to obtain it separately and use appropriate artifact storage.

## Future Improvements

- Retrain after excluding identifier columns and validate with a robust holdout strategy.
- Expose more relevant model features in the prediction form.
- Add automated tests for data preparation and API endpoints.
- Add CI checks and model/version tracking.
- Deploy the frontend and backend to a cloud platform.

## Author

**Rajan Kumar**  
Computer Science Undergraduate | Machine Learning & Data Science

---

Retain appropriate attribution and comply with the dataset's terms when sharing or extending this project.
