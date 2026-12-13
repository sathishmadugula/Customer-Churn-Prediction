import streamlit as st
import pandas as pd
import numpy as np
import joblib
st.set_page_config(page_title="Customer Churn Prediction",page_icon="📊",layout="wide")

st.markdown("""
<style>
    .stApp {
        background-color: #F4F7FB;
    }

    h1 {
        color: #17365D;
        font-weight: 700;
    }

    h2, h3 {
        color: #24476B;
    }

    .stButton > button {
        background-color: #17365D;
        color: white;
        border-radius: 8px;
        border: none;
        padding: 10px 22px;
        font-weight: 600;
    }

    .stButton > button:hover {
        background-color: #285A8E;
        color: white;
    }

    [data-testid="stMetric"] {
        background-color: white;
        padding: 18px;
        border-radius: 10px;
        border: 1px solid #E1E8F0;
    }
</style>
""", unsafe_allow_html=True)

st.title("📊 Customer Churn Prediction")

st.markdown(
    "### Telecom Customer Retention Intelligence"
)

st.write(
    "Analyze customer information and predict potential churn "
    "using a Machine Learning model."
)

st.divider()

# Model Information Cards
col1, col2 = st.columns(2)

with col1:
    st.metric("ML Model", "CatBoost")

with col2:
    st.metric("Decision Threshold", "25%")



model_bundle=joblib.load("models/churn_model_bundle.pkl")
model=model_bundle["model"]
num_imputer=model_bundle["num_imputer"]
threshold=model_bundle["threshold"]
numerical_columns=model_bundle["numerical_columns"]
categorical_columns=model_bundle["categorical_columns"]
st.success("Machine Learning Model Loaded Successfully!")




reference_data = pd.read_csv("data/train_cleaned.csv")

reference_features = reference_data.drop(
    columns=["Churn", "CustomerID"]
)

st.divider()
st.header("👤 Customer Information")

st.caption(
    "Enter customer details below to analyze churn probability."
)

customer_data = {}

with st.form("customer_input_form"):
    st.markdown("#### Customer Profile")

    customer_id = st.number_input(

        "Customer ID",
        min_value=1,
        value=3000001
    )
    st.caption("Enter a unique customer ID for reference. It is not used by the ML model.")
    left_column, right_column = st.columns(2)

    with left_column:
        st.markdown("#### 📊 Numerical Features")

        for col in numerical_columns:
            default_value = reference_features[col].median()

            customer_data[col] = st.number_input(
                col,
                value=float(default_value),
                key=f"num_{col}"
            )

    with right_column:
        st.markdown("#### 🏷️ Categorical Features")

        for col in categorical_columns:
            options = sorted(
                reference_features[col]
                .fillna("Missing")
                .astype(str)
                .unique()
                .tolist()
            )

            customer_data[col] = st.selectbox(
                col,
                options=options,
                key=f"cat_{col}"
            )

    submitted = st.form_submit_button("🔍 Analyze Customer Churn",use_container_width=True)




if submitted:
    input_df=pd.DataFrame([customer_data])
    input_df=input_df[numerical_columns+categorical_columns]
    input_num=pd.DataFrame(num_imputer.transform(input_df[numerical_columns]),columns=numerical_columns)
    input_cat=(input_df[categorical_columns].fillna("Missing").astype(str))
    input_for_model=pd.concat([input_num,input_cat],axis=1)
    probability=model.predict_proba(input_for_model)[0][1]
    prediction="Yes" if probability>=threshold else "No"
    if probability >= 0.50:
        risk_level = "High Risk"
    elif probability >= threshold:
        risk_level = "Medium Risk"
    else:
        risk_level = "Low Risk"
    st.divider()
    st.header("🎯 Churn Prediction Result")
    st.caption("Model-generated prediction based on the customer information provided.")
    result_col1, result_col2 = st.columns(2)

    with result_col1:
        st.metric("Predicted Churn Probability",f"{probability*100:.2f}%",help="Estimated probability that the customer may churn. This is not a guaranteed outcome.")

    with result_col2:
        st.metric("Customer Risk Level", risk_level)
    if prediction == "Yes":
        st.error("⚠️ Prediction: Customer is likely to Churn")
        st.warning("Recommendation: Contact this customer, understand their concerns, ""and consider suitable retention offers.")

    else:
        st.success("✅ Prediction: Customer is unlikely to Churn")
        st.info("Recommendation: Maintain service quality and continue regular ""customer engagement.")





st.divider()
st.header("📂 Batch Churn Prediction")
st.caption("Upload a customer dataset in CSV format to generate churn predictions ""for multiple customers at once.")
st.markdown("#### 📄 Upload Customer Dataset")

uploaded_file = st.file_uploader("Choose a CSV file",type=["csv"],help="Upload a CSV containing all 56 required customer features.")

if uploaded_file is not None:
    batch_data=pd.read_csv(uploaded_file)
    st.subheader("Uploaded Data Preview")
    st.markdown("#### 👀 Dataset Preview")
    st.write("Total Customers:",len(batch_data))
    required_columns=numerical_columns+categorical_columns
    missing_columns=[col for col in required_columns if col not in batch_data.columns]
    if missing_columns:
        st.error("Uploaded CSV is missing required columns. Please upload a valid dataset.")
    
        st.write("Missing Columns:",missing_columns)
    else:
        st.success("CSV file validation successful!")
        batch_input=batch_data[required_columns].copy()
        batch_num=batch_input[numerical_columns].apply(pd.to_numeric,errors="coerce")
        batch_num=pd.DataFrame(num_imputer.transform(batch_num),columns=numerical_columns)
        batch_cat=(batch_input[categorical_columns].fillna("Missing").astype(str))
        batch_for_model=pd.concat([batch_num,batch_cat],axis=1)
        probabilities = model.predict_proba(batch_for_model)[:, 1]

        # Apply the selected threshold
        predictions = np.where(probabilities >= threshold,"Yes","No")

        # Create final results
        results = batch_data.copy()

        results["Churn Probability"] = probabilities
        results["Predicted Churn"] = predictions

        # Display results
        st.subheader("Batch Prediction Results")
        st.markdown("#### 📊 Batch Prediction Results")

        st.dataframe(results.head(10),use_container_width=True,hide_index=True)


        metric1, metric2, metric3 = st.columns(3)

        with metric1:
            st.metric(
                "Total Customers",
                len(results)
            )

        with metric2:
            st.metric(
                "Predicted Churn",
                (predictions == "Yes").sum()
            )

        with metric3:
            st.metric(
                "Predicted Non-Churn",
                (predictions == "No").sum()
            )
        csv_output=results.to_csv(index=False).encode("utf-8")
        st.download_button(label="📥 Download Prediction Results",data=csv_output,file_name="customer_churn_predictions.csv",mime="text/csv",use_container_width=True)
