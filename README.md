# Customer Churn Prediction & Retention Dashboard

An end-to-end machine learning project that predicts which telecom customers are
likely to churn, explains *why*, and presents the results for both data and
business stakeholders. The workflow runs as a set of Jupyter notebooks (so every
output is visible inline), ships an interactive Streamlit scorer, and feeds a
published Tableau dashboard.

**Author:** Parvathy J · [GitHub](https://github.com/ParvathyJayadevan) ·
[LinkedIn](https://www.linkedin.com/in/parvathy-jayadevan-042523250/)

**Skills demonstrated:** pandas · numpy · scipy · scikit-learn (full ML
workflow) · classification · imbalanced data (SMOTE) · model explainability
(SHAP) · SQL · Streamlit · Tableau.

---

## Problem

Acquiring a customer costs far more than keeping one. The business needs to know
**which customers are at risk of leaving** and **what drives that risk**, so
retention offers can be aimed at the right people. This project answers both and
quantifies the **monthly revenue at risk**.

## Dataset

The dataset is **included in this repository** at
`data/raw/WA_Fn-UseC_-Telco-Customer-Churn.csv`. It contains 7,043 customers and 21 features.

---

## Repository structure

```
churn-prediction-retention/
├── initial_setup.ipynb          # creates the venv_churn env + registers the Jupyter kernel
├── src/
│   ├── eda.ipynb                # exploratory data analysis (plots shown inline) -> reports/eda/*.png
│   ├── dataset_prep.ipynb       # clean raw data -> SQLite -> SQL feature query -> features.csv
│   ├── train.ipynb              # train & compare 3 models, save the best + scored dataset
│   ├── explain.ipynb            # SHAP explainability -> models/shap_summary.png
│   └── churn_risk_scorer.ipynb  # launches the Streamlit app
├── app/streamlit_app.py         # interactive single-customer churn scorer
├── sql/features.sql             # feature-engineering query (CASE bins, ratios, add-on counts)
├── reports/eda/                 # EDA figures (committed)
├── dashboard/                   # Tableau dashboard screenshot
├── models/                      # trained model + SHAP plot (committed)
├── data/{raw,processed}/        # dataset + generated features/scores (all committed)
├── requirements.txt
└── README.md
```

---

## How to run

Prerequisites: **Python 3.10+**.

1. **Set up the environment.** Open and run `initial_setup.ipynb` (it creates a
   local `venv_churn` environment, installs `requirements.txt` into it, and
   registers a Jupyter kernel named *Python (venv_churn)*).

2. **Explore the data.** Open and run `src/eda.ipynb` to see the profiling, the
   churn analyses, and the figures saved to `reports/eda/`.

3. **Run the notebooks in order**, selecting the *Python (venv_churn)* kernel.

   | Order | Notebook | Produces |
   |-------|----------|----------|
   | 1 | `src/dataset_prep.ipynb` | `data/processed/features.csv`, `churn.db` |
   | 2 | `src/train.ipynb` | `models/best_model.joblib`, `data/processed/scored_customers.csv` |
   | 3 | `src/explain.ipynb` | `models/shap_summary.png` |

4. **Launch the interactive scorer** — run `src/churn_risk_scorer.ipynb`.

5. **View the business dashboard.** Open the published Tableau report — the live
   link is in the [Tableau dashboard](#tableau-dashboard) section below.

---

## Exploratory Data Analysis

`src/eda.ipynb` profiles the **raw** data and derives every cleaning and
feature-engineering decision used in `src/dataset_prep.ipynb` — each finding is
mapped to the preprocessing step it motivates (see the summary table at the end
of the notebook). Figures are shown inline and saved to `reports/eda/`.

Key takeaways:
- **`TotalCharges` is stored as text with 11 blank, tenure-0 rows** → coerced to
  numeric and filled with 0.
- **"No internet service" / "No phone service" duplicate "No"** → normalised to "No".
- **Churn falls steadily across tenure bands** → the `tenure_band` feature.
- **More add-on services → less churn** → the `num_addons` feature.
- **Spend-per-tenure separates churners** → the `avg_monthly_spend` feature.
- **Churn is imbalanced (26.5%)** → SMOTE inside the training pipeline.

| Target balance | Churn rate by segment |
|---|---|
| ![Target balance](reports/eda/01_target_balance.png) | ![Churn by category](reports/eda/03_churn_by_category.png) |

| Numeric distributions by churn | Numeric correlations |
|---|---|
| ![Numeric distributions](reports/eda/02_numeric_distributions.png) | ![Correlation heatmap](reports/eda/04_correlation_heatmap.png) |

![Tenure vs monthly charges](reports/eda/05_tenure_vs_charges.png)

| Churn by tenure band → `tenure_band` | Churn by add-on count → `num_addons` |
|---|---|
| ![Churn by tenure band](reports/eda/06_churn_by_tenure_band.png) | ![Churn by add-ons](reports/eda/07_churn_by_num_addons.png) |

---

## Results

Three classifiers were trained inside an imbalanced-learn `Pipeline`
(scaling + one-hot encoding + SMOTE), evaluated on a stratified 20% hold-out
(1,409 customers).

| Model | ROC-AUC | PR-AUC | Recall (churn) | Accuracy |
|-------|:------:|:------:|:--------------:|:--------:|
| **Logistic Regression** | **0.840** | 0.637 | **0.799** | 0.740 |
| XGBoost | 0.835 | **0.643** | 0.612 | 0.778 |
| Random Forest | 0.826 | 0.610 | 0.567 | 0.767 |

**Logistic Regression** was selected as the best model by ROC-AUC.

### What drives churn (SHAP)

Global feature importance from the saved model:

![SHAP summary](models/shap_summary.png)

Month-to-month contracts, short tenure, high monthly charges, fiber-optic
internet, and electronic-check payment are the strongest churn signals.

### Business impact (from `scored_customers.csv`)

| KPI | Value |
|-----|-------|
| Customers scored | 7,043 |
| Overall churn rate | 26.5% |
| Total monthly revenue | $456,117 |
| Modelled monthly revenue at risk | $210,767 |

## Interactive Streamlit scorer

Enter a customer's profile and get a churn probability, a risk flag, and the
estimated monthly revenue at risk:

![Streamlit app](app/streamlit_screenshot.jpg)

---

## Tableau dashboard

The stakeholder view — KPI cards, churn-by-segment breakdowns, a charges
distribution, and a targeting table — is published on Tableau Public:

**🔗 Live dashboard:** [View on Tableau Public](https://public.tableau.com/views/Customerchurnandretention/Customerchurnandretention?:language=en-US&:sid=&:redirect=auth&:display_count=n&:origin=viz_share_link)

![Tableau dashboard](dashboard/tableau_public_customer_churn_retention.png)