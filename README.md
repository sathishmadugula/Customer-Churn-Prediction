# Customer Churn Prediction

**Telecom Customer Retention Intelligence using Machine Learning**

## 🚀 Live Demo

Try the deployed application here:

🔗 [Customer Churn Prediction App](https://customer-churn-prediction-k8si5w56xxscrxtyr3drga.streamlit.app/)

# Customer Churn Prediction

**Telecom Customer Retention Intelligence using Machine Learning**

## 📌 Project Overview

Customer churn is a major challenge for telecommunications companies. Losing existing customers can affect revenue and increase customer acquisition costs.

This project uses Machine Learning to identify customers who are likely to leave a telecom service. It helps businesses identify high-risk customers and take proactive retention actions.

The application supports:
- Individual customer churn prediction.
- Batch predictions using CSV uploads.
- Churn probability estimation.
- Customer risk classification.
- Business-oriented retention recommendations.

## 🎯 Business Problem

Telecom companies need to identify customers who are likely to discontinue their services.

The objective of this project is to build a predictive system that:
- Identifies potential churn customers.
- Estimates churn probability.
- Helps prioritize customer retention efforts.
- Supports data-driven business decisions.

## 📂 Dataset

**Dataset:** Cell2Cell Telecom Customer Churn

| Dataset | Records | Columns |
|---|---:|---:|
| Training dataset | 51,047 | 58 |
| Holdout dataset | 20,000 | 58 |

The training dataset contains the churn target. The holdout dataset does not contain target labels.

## ⚙️ Machine Learning Workflow

1. Data Understanding
2. Data Cleaning and Preprocessing
3. Exploratory Data Analysis (EDA)
4. Feature Engineering and Encoding
5. Model Training
6. Model Evaluation
7. Threshold Optimization
8. Model Saving and Deployment

## 🤖 Machine Learning Model

**Final Model: CatBoost Classifier**

The final model was selected after evaluating multiple approaches.

Key configuration:
- Algorithm: CatBoost
- Iterations: 970
- Depth: 6
- Learning Rate: 0.03
- Random Seed: 42
- Prediction Threshold: 0.25

CustomerID is excluded from model training.

## 📊 Model Evaluation

Validation performance at the selected threshold of 0.25:

| Metric | Score |
|---|---:|
| Precision | 0.3768 |
| Recall | 0.7642 |
| F1 Score | 0.5047 |
| ROC-AUC | 0.6873 |
| PR-AUC | 0.4670 |

**5-Fold Cross-Validation Results**

| Metric | Mean Score |
|---|---:|
| F1 Score | 0.4946 |
| ROC-AUC | 0.6841 |
| PR-AUC | 0.4666 |

These are validation results, not holdout accuracy. The holdout dataset does not contain actual churn labels, so its predictive accuracy cannot currently be measured.

## 🖥️ Application Features

### 1. Single Customer Prediction
- Enter individual customer information.
- Generate churn probability.
- Display predicted churn status.
- Show customer risk level.
- Provide business recommendations.

### 2. Batch Customer Prediction
- Upload a CSV file.
- Generate predictions for multiple customers.
- View prediction results.
- Download the output CSV file.

### 1. Single Customer Prediction

**Customer Input**

![Single Customer Input](screenshots/single_customer_input.png)
**Prediction Output**

![Single Customer Output](screenshots/single_customer_output.png)

### 2. Batch Customer Prediction

**CSV Upload**

![Batch Upload](screenshots/batch_upload.png)

**Batch Prediction Results**

![Batch Results](screenshots/batch_prediction_results.png)

## 🛠️ Technology Stack

- **Programming Language:** Python
- **Data Analysis:** Pandas, NumPy
- **Machine Learning:** CatBoost, Scikit-learn
- **Model Persistence:** Joblib
- **Web Application:** Streamlit
- **Development Environment:** VS Code, Jupyter Notebook
- **Version Control:** Git and GitHub
- **Deployment:** Streamlit Community Cloud

## 📁 Project Structure

```text
Customer-Churn-Prediction/
│
├── app.py
├── README.md
├── requirements.txt
├── .gitignore
│
├── data/
│   └── train_cleaned.csv
│
├── models/
│   └── churn_model_bundle.pkl
│
├── notebooks/
│   ├── data_cleaning.ipynb
│   ├── data_understanding.ipynb
│   ├── exploratory_data_analysis.ipynb
│   └── model_building.ipynb
│
└── screenshots/
    ├── single_customer_input.png
    ├── single_customer_output.png
    ├── batch_upload.png
    └── batch_prediction_results.png
```

## 💻 Installation and Setup

Clone the repository:

```bash
git clone https://github.com/sathishmadugula/Customer-Churn-Prediction.git
```

Navigate to the project directory:

```bash
cd Customer-Churn-Prediction
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the environment on Windows:

```bash
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the Streamlit application:

```bash
streamlit run app.py
```

## ⚠️ Limitations

- The model does not guarantee 100% correct predictions.
- Validation performance indicates moderate discrimination and room for improvement.
- The holdout dataset has no ground-truth churn labels, so independent holdout performance cannot be calculated.
- Risk categories (Low, Medium, High) are application-level indicators based on predefined probability thresholds and are not independently validated.

## 🔮 Future Improvements

- Improve model performance through feature engineering and hyperparameter optimization.
- Add explainability using SHAP.
- Monitor model performance with new customer data.
- Integrate real-time customer data.
- Improve retention recommendations using customer-level insights.

## 👨‍💻 Author

**Madugula Sathish Kumar**

B.Tech – Artificial Intelligence and Machine Learning

GitHub: [sathishmadugula](https://github.com/sathishmadugula)

---

*Built as a Machine Learning portfolio project focused on telecom customer retention and predictive analytics.*