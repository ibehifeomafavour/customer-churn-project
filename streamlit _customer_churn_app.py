
import streamlit as st
import pandas as pd
import pickle
import matplotlib.pyplot as plt

# =====================================
# 1. PAGE CONFIGURATION
# =====================================

st.set_page_config(
    page_title="Customer Churn Prediction",
    page_icon="📊",
    layout="wide"
)

# =====================================
# 2. LOAD TRAINED MODEL
# =====================================

@st.cache_resource
def load_model():
    with open("logistic_model.pkl", "rb") as file:
        return pickle.load(file)

model = load_model()

# =====================================
# 3. DASHBOARD HEADER
# =====================================

st.title("📊 Customer Churn Prediction Dashboard")

st.markdown("""
This Machine Learning application predicts whether a
telecommunication customer is likely to leave the company.

**Model Used:** Logistic Regression
""")

st.divider()

# =====================================
# 4. CUSTOMER INFORMATION
# =====================================

st.subheader("👤 Customer Information")

with st.form("customer_form"):

    col1, col2 = st.columns(2)

    with col1:

        gender = st.selectbox(
            "Gender", ["Female", "Male"]
        )

        senior = st.selectbox(
            "Senior Citizen", [0, 1]
        )

        partner = st.selectbox(
            "Partner", ["Yes", "No"]
        )

        dependents = st.selectbox(
            "Dependents", ["Yes", "No"]
        )

        tenure = st.number_input(
            "Tenure (Months)",
            min_value=0,
            max_value=100,
            value=12
        )

        phone = st.selectbox(
            "Phone Service", ["Yes", "No"]
        )

        multiple = st.selectbox(
            "Multiple Lines",
            ["No", "Yes", "No phone service"]
        )

        internet = st.selectbox(
            "Internet Service",
            ["DSL", "Fiber optic", "No"]
        )

        security = st.selectbox(
            "Online Security",
            ["Yes", "No", "No internet service"]
        )

    with col2:

        backup = st.selectbox(
            "Online Backup",
            ["Yes", "No", "No internet service"]
        )

        protection = st.selectbox(
            "Device Protection",
            ["Yes", "No", "No internet service"]
        )

        support = st.selectbox(
            "Tech Support",
            ["Yes", "No", "No internet service"]
        )

        tv = st.selectbox(
            "Streaming TV",
            ["Yes", "No", "No internet service"]
        )

        movies = st.selectbox(
            "Streaming Movies",
            ["Yes", "No", "No internet service"]
        )

        contract = st.selectbox(
            "Contract",
            ["Month-to-month", "One year", "Two year"]
        )

        paperless = st.selectbox(
            "Paperless Billing", ["Yes", "No"]
        )

        payment = st.selectbox(
            "Payment Method",
            [
                "Electronic check",
                "Mailed check",
                "Bank transfer (automatic)",
                "Credit card (automatic)"
            ]
        )

        monthly = st.number_input(
            "Monthly Charges",
            min_value=0.0,
            max_value=200.0,
            value=70.0
        )

        total = st.number_input(
            "Total Charges",
            min_value=0.0,
            max_value=10000.0,
            value=840.0
        )

    submitted = st.form_submit_button(
        "Predict Customer Churn",
        type="primary"
    )

# =====================================
# 5. MAKE PREDICTION
# =====================================

if submitted:

    customer = pd.DataFrame([{
        "gender": gender,
        "SeniorCitizen": senior,
        "Partner": partner,
        "Dependents": dependents,
        "tenure": tenure,
        "PhoneService": phone,
        "MultipleLines": multiple,
        "InternetService": internet,
        "OnlineSecurity": security,
        "OnlineBackup": backup,
        "DeviceProtection": protection,
        "TechSupport": support,
        "StreamingTV": tv,
        "StreamingMovies": movies,
        "Contract": contract,
        "PaperlessBilling": paperless,
        "PaymentMethod": payment,
        "MonthlyCharges": monthly,
        "TotalCharges": total
    }])

    prediction = model.predict(customer)[0]

    probabilities = model.predict_proba(customer)[0]

    classes = list(model.classes_)

    churn_probability = probabilities[
        classes.index("Yes")
    ] * 100

    stay_probability = probabilities[
        classes.index("No")
    ] * 100

    # =================================
    # 6. DISPLAY RESULTS
    # =================================

    st.divider()

    st.subheader("📈 Prediction Results")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Customer Prediction",
        "Churn" if prediction == "Yes" else "No Churn"
    )

    col2.metric(
        "Churn Probability",
        f"{churn_probability:.2f}%"
    )

    col3.metric(
        "Retention Probability",
        f"{stay_probability:.2f}%"
    )

    if prediction == "Yes":

        st.error(
            "⚠️ This customer is likely to leave the company."
        )

        st.write(
            "Recommendation: Consider customer retention "
            "strategies and personalized offers."
        )

    else:

        st.success(
            "✅ This customer is likely to remain with the company."
        )

    # =================================
    # 7. PROBABILITY VISUALIZATION
    # =================================

    st.subheader("Churn Probability Analysis")

    chart_data = pd.DataFrame({
        "Customer Status": ["Churn", "Stay"],
        "Probability (%)": [
            churn_probability,
            stay_probability
        ]
    })

    st.bar_chart(
        chart_data.set_index("Customer Status")
    )

    st.caption(
        "Prediction generated using the trained "
        "Logistic Regression pipeline."
    )