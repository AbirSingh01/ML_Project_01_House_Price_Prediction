import streamlit as st
import pandas as pd
import joblib

# ---------------- PAGE CONFIGURATION ----------------

st.set_page_config(
    page_title="House Price Predictor",
    page_icon="🏠",
    layout="wide"
)

# ---------------- LOAD TRAINED MODEL ----------------

model = joblib.load("models/house_price_model.pkl")

# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>
.main {
    background-color: #f5f7fa;
}

.title {
    font-size: 40px;
    font-weight: bold;
    color: #1f4e79;
}

.subtitle {
    font-size: 18px;
    color: #555555;
}

.prediction-box {
    padding: 25px;
    border-radius: 12px;
    background-color: #e8f5e9;
    text-align: center;
    border: 1px solid #a5d6a7;
}

</style>
""", unsafe_allow_html=True)

# ---------------- SIDEBAR ----------------

st.sidebar.title("🏠 House Predictor")

st.sidebar.write("Machine Learning Project")

st.sidebar.divider()

st.sidebar.subheader("About Project")

st.sidebar.write(
    "This application predicts house prices "
    "using Multiple Linear Regression."
)

st.sidebar.write("**Technologies Used:**")
st.sidebar.write("- Python")
st.sidebar.write("- Pandas")
st.sidebar.write("- Scikit-learn")
st.sidebar.write("- Streamlit")

st.sidebar.divider()

st.sidebar.caption("Developed by Abir Singh")

# ---------------- MAIN TITLE ----------------

st.markdown(
    '<p class="title">🏠 House Price Prediction</p>',
    unsafe_allow_html=True
)

st.markdown(
    '<p class="subtitle">Predict estimated house prices using Machine Learning.</p>',
    unsafe_allow_html=True
)

st.divider()

# ---------------- USER INPUT ----------------

st.subheader("Enter House Details")

col1, col2, col3 = st.columns(3)

with col1:
    area = st.number_input(
        "📐 Area (Square Feet)",
        min_value=100,
        max_value=10000,
        value=2000,
        step=100
    )

with col2:
    bedrooms = st.number_input(
        "🛏️ Number of Bedrooms",
        min_value=1,
        max_value=10,
        value=3
    )

with col3:
    bathrooms = st.number_input(
        "🚿 Number of Bathrooms",
        min_value=1,
        max_value=10,
        value=2
    )

st.divider()

# ---------------- PREDICTION ----------------

if st.button("🔍 Predict House Price", use_container_width=True):

    new_house = pd.DataFrame({
        "Area": [area],
        "Bedrooms": [bedrooms],
        "Bathrooms": [bathrooms]
    })

    predicted_price = model.predict(new_house)[0]

    st.success("Prediction Completed Successfully!")

    st.markdown(
        f"""
        <div class="prediction-box">
            <h3>Estimated House Price</h3>
            <h1>₹ {predicted_price:,.2f}</h1>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.write("### 🏡 House Details")

    result_col1, result_col2, result_col3 = st.columns(3)

    result_col1.metric("Area", f"{area} sq. ft.")
    result_col2.metric("Bedrooms", bedrooms)
    result_col3.metric("Bathrooms", bathrooms)

st.divider()

# ---------------- FOOTER ----------------

st.caption(
    "Note: This project uses a small synthetic dataset "
    "for educational purposes. Predictions are not real-market valuations."
)