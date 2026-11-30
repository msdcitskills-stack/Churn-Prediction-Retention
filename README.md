# Customer Churn Prediction & Retention Dashboard

<div align="center">

**An end-to-end analytics and machine learning project that identifies telecom customers likely to leave, explains the factors behind the prediction, estimates revenue at risk, and supports targeted retention decisions.**

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![scikit-learn](https://img.shields.io/badge/scikit--learn-ML-F7931E?logo=scikitlearn&logoColor=white)](https://scikit-learn.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-App-FF4B4B?logo=streamlit&logoColor=white)](https://streamlit.io/)
[![Tableau](https://img.shields.io/badge/Tableau-Dashboard-1F77B4)](https://public.tableau.com/)

**Author:** [Parvathy J](https://github.com/ParvathyJayadevan) · [LinkedIn](https://www.linkedin.com/in/parvathy-jayadevan-042523250/)

</div>

---

## Table of Contents

- [Project Summary](#project-summary)
- [Business Problem](#business-problem)
- [Project Goals](#project-goals)
- [Dataset](#dataset)
- [Data Dictionary](#data-dictionary)
- [Project Workflow](#project-workflow)
- [Repository Structure](#repository-structure)
- [Technology Stack](#technology-stack)
- [Methodology](#methodology)
- [Model Results](#model-results)
- [Model Explainability](#model-explainability)
- [Business Impact and Revenue at Risk](#business-impact-and-revenue-at-risk)
- [Interactive Streamlit Scorer](#interactive-streamlit-scorer)
- [Tableau Business Dashboard](#tableau-business-dashboard)
- [Installation and Setup](#installation-and-setup)
- [How to Run the Project](#how-to-run-the-project)
- [Generated Outputs](#generated-outputs)
- [Key Findings](#key-findings)
- [Limitations](#limitations)
- [Future Improvements](#future-improvements)
- [Skills Demonstrated](#skills-demonstrated)

---

## Project Summary

Customer churn occurs when a customer stops using a company's service. In telecom, churn has a direct impact on recurring revenue and retention costs, because acquiring a new customer generally costs more than retaining an existing one.

This project builds a complete churn prediction solution using the IBM Telco Customer Churn dataset. It covers:

- Raw data profiling and exploratory data analysis
- Data cleaning and feature engineering
- SQL-based feature transformation
- SQLite data storage
- Logistic Regression, Random Forest, and XGBoost model comparison
- Handling class imbalance with SMOTE
- Model evaluation on a stratified hold-out dataset
- Global model explanation with SHAP
- Customer-level churn scoring
- Revenue-at-risk calculation
- An interactive Streamlit prediction application
- A Tableau dashboard for business stakeholders

The final result is not only a probability score. It provides a customer-level view of risk and estimated monthly revenue exposure, along with the factors that most strongly influence churn.

---

## Business Problem

A telecom company needs to identify customers who are likely to cancel their service before they leave. Retention teams can then prioritize outreach and make better decisions about incentives, contract offers, and service improvements.

The project answers four practical questions:

1. **Which customers are at risk of churn?**
2. **How strongly do the available customer features indicate churn?**
3. **Which factors increase or reduce churn risk?**
4. **How much monthly revenue is exposed across the customer base?**

The system provides a churn probability for every customer and combines it with monthly charges to estimate:

```text
Revenue at risk = Churn probability × Monthly charges
```

This value is a model-derived risk estimate, not a confirmed loss amount.

---

## Project Goals

- Explore and visualize customer behavior, service usage, billing patterns, and churn
- Clean inconsistent and missing values
- Create reusable and interpretable customer features
- Train and compare multiple classification algorithms
- Address the minority-class problem in churn prediction
- Select a model using measurable hold-out performance
- Explain the final model's global predictions
- Score all customers in the dataset
- Build an interactive interface for single-customer predictions
- Present portfolio and business metrics in Tableau

---

## Dataset

The included dataset is located at:

```text
data/raw/WA_Fn-UseC_-Telco-Customer-Churn.csv
```

| Attribute | Value |
|---|---:|
| Raw rows | 7,043 |
| Raw columns | 21 |
| Target column | `Churn` |
| Churned customers | 1,869 |
| Retained customers | 5,174 |
| Overall churn rate | 26.5% |

The dataset contains demographic information, account information, phone and internet services, contract terms, billing details, and the historical churn label.

---

## Data Dictionary

### Customer and account fields

| Column | Description |
|---|---|
| `customerID` | Unique customer identifier |
| `gender` | Male or Female |
| `SeniorCitizen` | Whether the customer is a senior citizen (0 or 1) |
| `Partner` | Whether the customer has a partner |
| `Dependents` | Whether the customer has dependents |
| `tenure` | Number of months the customer has remained with the company |
| `Contract` | Month-to-month, one-year, or two-year contract |
| `PaperlessBilling` | Whether paperless billing is enabled |
| `PaymentMethod` | Electronic check, mailed check, bank transfer, or credit card |

### Service fields

| Column | Description |
|---|---|
| `PhoneService` | Whether phone service is active |
| `MultipleLines` | Whether multiple lines are active |
| `InternetService` | DSL, fiber optic, or no internet service |
| `OnlineSecurity` | Whether online security is active |
| `OnlineBackup` | Whether online backup is active |
| `DeviceProtection` | Whether device protection is active |
| `TechSupport` | Whether technical support is active |
| `StreamingTV` | Whether TV streaming is active |
| `StreamingMovies` | Whether movie streaming is active |

### Billing and target fields

| Column | Description |
|---|---|
| `MonthlyCharges` | Customer's current monthly bill |
| `TotalCharges` | Cumulative charges billed over the customer's tenure |
| `Churn` | Historical outcome: `Yes` or `No` |

### Engineered features

| Feature | Definition |
|---|---|
| `tenure_band` | `0-1yr` for 0–12 months, `1-2yr` for 13–24 months, `2-4yr` for 25–48 months, and `4yr+` for more than 48 months |
| `avg_monthly_spend` | `TotalCharges / tenure`; monthly charges are used for tenure of zero |
| `num_addons` | Count of active add-on services across online security, technical support, streaming TV, and streaming movies |

---

## Project Workflow

```text
Raw CSV Dataset
      │
      ▼
Data Cleaning
  • Convert TotalCharges to numeric
  • Fill 11 missing values for tenure-zero customers
  • Normalize "No internet service" and "No phone service" to "No"
      │
      ▼
SQLite: customers table
      │
      ▼
SQL Feature Engineering
  • tenure_band
  • avg_monthly_spend
  • num_addons
      │
      ▼
features.csv
      │
      ▼
Train / Hold-out Split
  • 80% training
  • 20% hold-out testing
  • Stratified split
      │
      ▼
Preprocessing + SMOTE
  • Numeric scaling
  • Categorical one-hot encoding
  • Oversampling applied inside each training pipeline
      │
      ├──────── Logistic Regression
      ├──────── Random Forest
      └──────── XGBoost
      │
      ▼
Best Model Selected by ROC-AUC
      │
      ├──────── Joblib model artifact
      ├──────── Customer scoring CSV
      ├──────── SHAP summary plot
      ├──────── Streamlit application
      └──────── Tableau dashboard
```

---

## Repository Structure

```text
Churn-Prediction-Retention/
├── initial_setup.ipynb                 # Creates the venv_churn environment
├── src/
│   ├── eda.ipynb                       # Exploratory data analysis
│   ├── dataset_prep.ipynb              # Cleaning, SQLite, and SQL feature pipeline
│   ├── train.ipynb                     # Model comparison and scoring
│   ├── explain.ipynb                   # SHAP model explanation
│   └── churn_risk_scorer.ipynb         # Launches the Streamlit app
├── app/
│   ├── streamlit_app.py                # Interactive churn-risk scorer
│   └── streamlit_screenshot.jpg        # Application preview
├── sql/
│   └── features.sql                    # SQL feature-engineering query
├── data/
│   ├── raw/
│   │   └── WA_Fn-UseC_-Telco-Customer-Churn.csv
│   └── processed/
│       ├── churn.db                    # SQLite customer database
│       ├── features.csv                # Prepared feature table
│       └── scored_customers.csv        # All customers with probability and revenue at risk
├── models/
│   ├── best_model.joblib               # Selected fitted pipeline
│   └── shap_summary.png                # Global SHAP feature summary
├── reports/
│   └── eda/
│       ├── 01_target_balance.png
│       ├── 02_numeric_distributions.png
│       ├── 03_churn_by_category.png
│       ├── 04_correlation_heatmap.png
│       ├── 05_tenure_vs_charges.png
│       ├── 06_churn_by_tenure_band.png
│       ├── 07_churn_by_num_addons.png
│       └── 08_avg_spend_by_churn.png
├── dashboard/
│   └── tableau_public_customer_churn_retention.png
├── requirements.txt
└── README.md
```

---

## Technology Stack

| Category | Tools |
|---|---|
| Programming | Python 3.10+ |
| Data analysis | pandas, NumPy, SciPy |
| Visualization | Matplotlib, Seaborn |
| Machine learning | scikit-learn |
| Imbalanced learning | imbalanced-learn / SMOTE |
| Gradient boosting | XGBoost |
| Model explanation | SHAP |
| Data storage | SQLite, SQL |
| Model persistence | Joblib |
| Interactive app | Streamlit |
| Business intelligence | Tableau Public |
| Development environment | JupyterLab, Jupyter Notebook, VS Code |

---

## Methodology

### 1. Exploratory data analysis

The EDA notebook profiles the raw dataset, identifies malformed values and category inconsistencies, and saves eight charts for presentation.

Important findings include:

- `TotalCharges` is stored as text because 11 blank values are present in the raw file.
- All 11 blank `TotalCharges` records belong to customers with zero tenure.
- Three-way “No” labels exist for some service fields and are normalized for cleaner categories.
- Churn decreases as tenure increases.
- Churn is 47.4% in the 0–1 year tenure band and 9.5% in the 4+ year band.
- Customers with more add-on services generally show lower churn.
- Average monthly spend is higher among churned customers.
- The data is imbalanced, with 26.5% churners.

### 2. Data cleaning

The data preparation notebook:

- Converts `TotalCharges` to numeric
- Replaces the 11 missing charges with `0.0`
- Maps `No internet service` and `No phone service` to `No`
- Loads the cleaned data into a SQLite table named `customers`
- Executes `sql/features.sql`
- Writes the 7,043-row prepared feature table to `features.csv`

### 3. Feature engineering

SQL derives three features:

- **Tenure band:** converts continuous tenure into a business-friendly cohort
- **Average monthly spend:** combines tenure and cumulative charges
- **Add-on count:** measures service engagement

The final modeling table contains 20 columns, with `customerID` excluded from model input.

### 4. Data splitting

The data is split into:

- **80% training:** 5,634 customers
- **20% testing:** 1,409 customers

The split is stratified to preserve the churn proportion and uses `random_state=42` for reproducibility.

### 5. Preprocessing

The modeling pipeline:

1. Standardizes numeric columns with `StandardScaler`
2. One-hot encodes categorical columns with `OneHotEncoder(handle_unknown="ignore")`
3. Applies SMOTE to the training fold only
4. Fits the selected classifier

SMOTE is included in the imbalanced-learn pipeline so it does not directly alter the held-out test set.

### 6. Candidate models

| Model | Key configuration |
|---|---|
| Logistic Regression | 1,000 maximum iterations, balanced class weights |
| Random Forest | 400 trees, unlimited depth, 42 random seed |
| XGBoost | 400 estimators, 0.05 learning rate, depth 5 |

The final model is selected based on the highest ROC-AUC on the stratified test hold-out.

---

## Model Results

The following metrics were measured on the 1,409-customer hold-out set.

| Model | ROC-AUC | PR-AUC | Churn precision | Churn recall | Churn F1 | Accuracy |
|---|---:|---:|---:|---:|---:|---:|
| **Logistic Regression** | **0.840** | 0.637 | 0.507 | **0.799** | 0.620 | 0.740 |
| XGBoost | 0.835 | **0.643** | 0.577 | 0.612 | 0.594 | 0.778 |
| Random Forest | 0.826 | 0.610 | 0.561 | 0.567 | 0.564 | 0.767 |

**Logistic Regression was selected as the best model because it achieved the highest ROC-AUC.**

### Metric interpretation

- **ROC-AUC:** Measures ranking quality across every possible probability threshold.
- **PR-AUC:** Summarizes precision and recall trade-off and is useful for an imbalanced target.
- **Recall:** The proportion of actual churners identified as churners.
- **Precision:** The proportion of predicted churners who actually churn.
- **Accuracy:** The proportion of all hold-out customers classified correctly.

At the default 0.50 probability threshold, Logistic Regression identifies 79.9% of actual churners in the hold-out set. It does this at the cost of lower precision than XGBoost.

---

## Model Explainability

SHAP is used to explain the selected model globally:

![SHAP summary](models/shap_summary.png)

The strongest churn signals found in the project are:

- Month-to-month contracts
- Short tenure
- Higher monthly charges
- Fiber-optic internet service
- Electronic check payment

Longer tenure and longer-term contracts are associated with lower churn risk. Because SHAP describes model behavior, the factors are explanatory indicators rather than proof of direct causation.

---

## Business Impact and Revenue at Risk

The full customer dataset is scored by the selected model and stored in:

```text
data/processed/scored_customers.csv
```

| KPI | Value |
|---|---:|
| Customers scored | 7,043 |
| Actual churners in source dataset | 1,869 |
| Overall churn rate | 26.5% |
| Total monthly customer revenue | $456,116.60 |
| Modelled monthly revenue at risk | $210,767.33 |
| Customers above the 0.50 risk threshold | 2,920 |

`revenue_at_risk` is calculated as:

```text
churn_probability × MonthlyCharges
```

This metric helps teams rank customers for outreach and estimate the potential size of at-risk recurring revenue. It is not the cost of a guaranteed lost customer and does not include campaign cost or expected recovery value.

---

## Interactive Streamlit Scorer

The Streamlit application accepts a customer's profile and returns:

- Predicted churn probability
- High-risk or low-risk classification
- Estimated monthly revenue at risk

The interface can collect tenure, monthly charges, contract type, internet service, payment method, household details, paperless billing, online security, and technical support.

![Streamlit customer churn scorer](app/streamlit_screenshot.jpg)

---

## Tableau Business Dashboard

The Tableau dashboard provides a stakeholder-oriented view of the scored customer data:

- Churn KPIs
- Churn by contract
- Churn by tenure band
- Churn by internet service
- Churn by payment method
- Monthly charges distribution
- Customer targeting data

The Tableau output is also saved locally:

![Tableau dashboard](dashboard/tableau_public_customer_churn_retention.png)

**Live Tableau dashboard:** [Customer Churn and Retention](https://public.tableau.com/views/Customerchurnandretention/Customerchurnandretention?:language=en-US&:sid=&:redirect=auth&:display_count=n&:origin=viz_share_link)

---

## Installation and Setup

### Prerequisites

- Windows
- Python 3.10 or newer
- JupyterLab or Jupyter Notebook
- Git, optionally for repository management
- Tableau Desktop or Tableau Public only if editing the dashboard

### Option 1: Notebook-managed setup

Open `initial_setup.ipynb` in Jupyter and run all cells. The notebook creates a local `venv_churn` environment, installs `requirements.txt`, and registers a kernel named:

```text
Python (venv_churn)
```

### Option 2: Manual setup

From the repository root in PowerShell:

```powershell
python -m venv venv_churn
.\venv_churn\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m ipykernel install --user --name venv_churn --display-name "Python (venv_churn)"
jupyter lab
```

If PowerShell blocks environment activation, run:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\venv_churn\Scripts\Activate.ps1
```

---

## How to Run the Project

Run the notebooks in the following order and select the **Python (venv_churn)** kernel:

| Order | Notebook | Purpose |
|---:|---|---|
| 1 | `src/eda.ipynb` | Explore the raw dataset and create EDA reports |
| 2 | `src/dataset_prep.ipynb` | Clean data, write SQLite, run SQL, and create feature data |
| 3 | `src/train.ipynb` | Train candidate models and save the best model |
| 4 | `src/explain.ipynb` | Explain the selected model with SHAP |
| 5 | `src/churn_risk_scorer.ipynb` | Launch the Streamlit application |

Alternatively, launch Streamlit directly after the model artifact has been created:

```powershell
.\venv_churn\Scripts\Activate.ps1
streamlit run app/streamlit_app.py
```

Streamlit prints a local URL, normally similar to:

```text
http://localhost:8501
```

---

## Generated Outputs

| Output | Path | Description |
|---|---|---|
| Cleaned feature data | `data/processed/features.csv` | Modeling-ready customer table |
| SQLite database | `data/processed/churn.db` | Cleaned customer table named `customers` |
| Trained model | `models/best_model.joblib` | Fitted preprocessing and Logistic Regression pipeline |
| Customer predictions | `data/processed/scored_customers.csv` | Churn probability and monthly revenue at risk |
| SHAP summary | `models/shap_summary.png` | Global feature-impact visualization |
| EDA charts | `reports/eda/*.png` | Univariate, categorical, correlation, and tenure visuals |
| App screenshot | `app/streamlit_screenshot.jpg` | Preview of the interactive scorer |
| Tableau screenshot | `dashboard/tableau_public_customer_churn_retention.png` | Stakeholder dashboard preview |

---

## Key Findings

- 26.5% of the 7,043 customers in the dataset churned.
- Month-to-month customers are at substantially higher risk than annual or two-year contract customers.
- Churn decreases steadily with tenure:
  - 0–1 year: 47.4%
  - 1–2 years: 28.7%
  - 2–4 years: 20.4%
  - 4+ years: 9.5%
- Customers with more add-ons generally show lower churn, although tenure and contract structure also influence this relationship.
- Fiber-optic service and electronic check payment are associated with higher modelled risk.
- The selected Logistic Regression model provides a strong ROC-AUC and the highest churn recall among the three candidates.
- The scored monthly revenue at risk is $210,767.33 under the model probabilities.

---

## Limitations

- The dataset is historical and may not represent all current customer populations.
- The model is based on a cross-sectional view; it does not use sequence or time-to-churn data.
- Revenue at risk is probabilistic and does not include campaign cost or the expected probability of successful retention.
- The 0.50 classification threshold may not be the optimal business threshold.
- SMOTE changes training distributions and should be tuned carefully for production use.
- SHAP indicates feature contribution to model predictions, not causal impact.
- The Streamlit app includes a limited set of editable fields and does not expose every raw dataset field.
- The project does not include real-time data ingestion, model monitoring, or deployment infrastructure.
- Metrics should be revalidated on later and independent datasets before operational use.

---

## Future Improvements

- Add hyperparameter optimization and cross-validation
- Compare additional algorithms and calibrated classifiers
- Introduce threshold optimization based on retention campaign cost
- Use cost-sensitive learning and profit curves
- Perform model fairness and subgroup performance analysis
- Add customer-level SHAP explanations to the app
- Export targeted retention campaigns from the scored customer table
- Automate the pipeline using scripts or orchestration tools
- Add unit tests and data validation checks
- Track experiments with MLflow or a similar tool
- Add API deployment with FastAPI
- Deploy the Streamlit application to a hosted environment
- Schedule regular model retraining and drift monitoring
- Extend the Tableau model with live database refreshes

---

## Skills Demonstrated

This project demonstrates:

- End-to-end data science workflow design
- Python data analysis with pandas and NumPy
- Exploratory data analysis and visualization
- SQL feature engineering
- SQLite database integration
- Binary classification
- Imbalanced-data handling
- Scikit-learn preprocessing and pipelines
- Model comparison and reproducible evaluation
- XGBoost and ensemble methods
- SHAP model explainability
- Revenue impact estimation
- Interactive Streamlit application development
- Tableau dashboard reporting
- Jupyter Notebook documentation
- GitHub project organization and README documentation
