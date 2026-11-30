-- Feature query run against the SQLite table `customers` created by data_prep.py.
-- Demonstrates CASE binning, derived ratios, and tenure cohorts in SQL rather
-- than pandas, so the feature logic is portable to a real warehouse.

SELECT
    customerID,

    -- Demographics
    gender,
    SeniorCitizen,
    Partner,
    Dependents,

    -- Account
    tenure,
    Contract,
    PaperlessBilling,
    PaymentMethod,
    MonthlyCharges,
    TotalCharges,

    -- Services
    InternetService,
    OnlineSecurity,
    TechSupport,
    StreamingTV,
    StreamingMovies,

    -- Derived: tenure cohort
    CASE
        WHEN tenure <= 12 THEN '0-1yr'
        WHEN tenure <= 24 THEN '1-2yr'
        WHEN tenure <= 48 THEN '2-4yr'
        ELSE '4yr+'
    END AS tenure_band,

    -- Derived: average spend per month of tenure (guard against div by zero)
    CASE WHEN tenure > 0 THEN ROUND(TotalCharges * 1.0 / tenure, 2)
         ELSE MonthlyCharges
    END AS avg_monthly_spend,

    -- Derived: count of add-on services the customer pays for
    (
        (CASE WHEN OnlineSecurity  = 'Yes' THEN 1 ELSE 0 END) +
        (CASE WHEN TechSupport     = 'Yes' THEN 1 ELSE 0 END) +
        (CASE WHEN StreamingTV     = 'Yes' THEN 1 ELSE 0 END) +
        (CASE WHEN StreamingMovies = 'Yes' THEN 1 ELSE 0 END)
    ) AS num_addons,

    Churn
FROM customers;
