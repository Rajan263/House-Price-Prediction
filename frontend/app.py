import streamlit as st
import requests
import os

# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="House Price Predictor",
    page_icon="🏡",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==========================================
# API CONFIGURATION
# ==========================================
API_URL = os.getenv(
    "API_URL",
    "http://127.0.0.1:8000/predict"
)

# ==========================================
# CUSTOM CSS
# ==========================================

st.markdown("""
<style>
[data-testid="stMetric"] {
    background-color: #eef4ff !important;
    padding: 25px !important;
    border-radius: 12px !important;
    border: 1px solid #d5e3fa !important;
}

/* Metric labels */

[data-testid="stMetricLabel"] {
    color: #14213d !important;
}

/* Metric values */

[data-testid="stMetricValue"] {
    color: #14213d !important;
    font-weight: 800 !important;
}

/* Section headings */

.section-title {
    color: #8ab4ff !important;
    font-size: 22px;
    font-weight: 700;
    margin-top: 15px;
}
</style>
""", unsafe_allow_html=True)
# ==========================================
# SIDEBAR
# ==========================================

with st.sidebar:

    st.title("🏡 House Predictor")

    st.write("Machine Learning Application")

    st.divider()

    st.subheader("Project Information")

    st.write("**Algorithm:** XGBoost")

    st.write("**Backend:** FastAPI")

    st.write("**Frontend:** Streamlit")

    st.write("**Dataset:** Ames Housing")

    st.divider()

    st.info(
        "Enter property information to estimate "
        "its selling price."
    )


# ==========================================
# HEADER
# ==========================================

# ==========================================
# HEADER
# ==========================================

from textwrap import dedent

st.markdown(
    dedent("""
    <div class="header-box">
        <h1>🏠 House Price Prediction</h1>
        <p>
            Estimate property prices using a trained
            XGBoost Machine Learning model.
        </p>
    </div>
    """),
    unsafe_allow_html=True
)
# PROPERTY INPUT FORM
# ==========================================

st.markdown(
    '<p class="section-title">🏘️ Property Information</p>',
    unsafe_allow_html=True
)

with st.form("prediction_form"):

    col1, col2 = st.columns(2)

    # --------------------------------------
    # PROPERTY DETAILS
    # --------------------------------------

    with col1:

        st.subheader("Property Details")

        neighborhood = st.text_input(
            "Neighborhood",
            value="NAmes"
        )

        ms_zoning = st.text_input(
            "Zoning Classification",
            value="RL"
        )

        overall_qual = st.slider(
            "Overall Quality",
            1, 10, 5
        )

        overall_cond = st.slider(
            "Overall Condition",
            1, 10, 5
        )

        lot_area = st.number_input(
            "Lot Area (sq ft)",
            min_value=1,
            value=8000
        )

        gr_liv_area = st.number_input(
            "Living Area (sq ft)",
            min_value=1,
            value=1500
        )

        total_bsmt_sf = st.number_input(
            "Basement Area (sq ft)",
            min_value=0,
            value=800
        )

        bedroom_abvgr = st.number_input(
            "Bedrooms",
            min_value=0,
            value=3
        )

        full_bath = st.number_input(
            "Full Bathrooms",
            min_value=0,
            value=2
        )

        half_bath = st.number_input(
            "Half Bathrooms",
            min_value=0,
            value=1
        )

    # --------------------------------------
    # CONSTRUCTION DETAILS
    # --------------------------------------

    with col2:

        st.subheader("Construction & Facilities")

        year_built = st.number_input(
            "Year Built",
            min_value=1800,
            max_value=2010,
            value=2000
        )

        year_remod_add = st.number_input(
            "Year Remodeled",
            min_value=1800,
            max_value=2010,
            value=2005
        )

        garage_cars = st.number_input(
            "Garage Capacity",
            min_value=0.0,
            value=2.0
        )

        garage_area = st.number_input(
            "Garage Area (sq ft)",
            min_value=0,
            value=400
        )

        fireplaces = st.number_input(
            "Fireplaces",
            min_value=0,
            value=0
        )

        pool_area = st.number_input(
            "Pool Area (sq ft)",
            min_value=0,
            value=0
        )

        mo_sold = st.selectbox(
            "Sale Month",
            options=list(range(1, 13)),
            index=5
        )

        yr_sold = st.selectbox(
            "Sale Year",
            options=list(range(2006, 2011)),
            index=4
        )

    st.divider()

    submit = st.form_submit_button(
        "🔍 Predict House Price",
        use_container_width=True
    )


# ==========================================
# PREDICTION RESULT
# ==========================================

if submit:

    input_data = {

        "neighborhood": neighborhood,
        "ms_zoning": ms_zoning,

        "overall_qual": overall_qual,
        "overall_cond": overall_cond,

        "lot_area": lot_area,
        "gr_liv_area": gr_liv_area,
        "total_bsmt_sf": total_bsmt_sf,

        "bedroom_abvgr": bedroom_abvgr,
        "full_bath": full_bath,
        "half_bath": half_bath,

        "year_built": year_built,
        "year_remod_add": year_remod_add,

        "garage_cars": garage_cars,
        "garage_area": garage_area,

        "fireplaces": fireplaces,
        "pool_area": pool_area,

        "mo_sold": mo_sold,
        "yr_sold": yr_sold
    }

    try:

        with st.spinner("Analyzing property details..."):

            response = requests.post(
                API_URL,
                json=input_data,
                timeout=30
            )

        if response.status_code == 200:

            result = response.json()

            price = result["predicted_house_price"]

            st.balloons()

            st.divider()

            st.success("Prediction completed successfully!")

            st.subheader("📊 Prediction Result")

            col1, col2 = st.columns(2)

            with col1:

                st.metric(
                    "Estimated House Price",
                    f"${price:,.2f}"
                )

            with col2:

                st.metric(
                    "Machine Learning Model",
                    result["algorithm"]
                )

            st.info(
                "The estimated price is generated using "
                "your trained XGBoost model."
            )

            st.caption(
                "This is an approximate model prediction, "
                "not a professional property valuation."
            )

        else:

            st.error(
                f"Prediction failed: {response.status_code}"
            )

            st.write(response.text)

    except requests.exceptions.ConnectionError:

        st.error(
            "Backend connection failed. "
            "Please start the FastAPI server."
        )

    except requests.exceptions.Timeout:

        st.error("Request timed out. Please try again.")

    except Exception as error:

        st.error(f"Unexpected error: {error}")


# ==========================================
# FOOTER
# ==========================================

st.divider()

st.markdown("""
<div class="footer">

    House Price Prediction Project<br>

    Built using Python | XGBoost | FastAPI | Streamlit

</div>
""", unsafe_allow_html=True)