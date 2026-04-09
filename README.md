# Job Market Analysis & Salary Prediction System

## 🚀 Project Overview
This project is an end-to-end data engineering and machine learning solution designed to analyze global job market trends and predict salaries for tech roles. It covers the full data lifecycle: from raw data generation and cleaning to SQL integration, predictive modeling, and executive dashboarding.

## 🛠 Tech Stack
-   **Python**: Pandas, NumPy, Scikit-Learn (ML), Matplotlib & Seaborn (EDA)
-   **SQL**: SQLite (compatible with MySQL/PostgreSQL) for structured storage
-   **Power BI**: Interactive visualization and KPI tracking
-   **Machine Learning**: Random Forest Regressor for salary prediction

## 📂 Project Structure
```bash
├── data/               # Raw and Cleaned datasets (.csv)
├── scripts/            # Python automation scripts for ETL and ML
│   ├── data_generator.py   # Simulates raw job postings
│   ├── data_cleaning.py    # Standardizes salary and cleans data
│   ├── eda_analysis.py     # Generates statistical visualizations
│   ├── db_integration.py   # Loads data into SQL and runs queries
│   └── model_training.py   # Trains and saves the ML model
├── sql/                # SQL schema and analytical queries
├── models/             # Serialized ML models (.pkl)
├── plots/              # EDA visualization outputs (.png)
├── powerbi/            # Dashboard design and KPI specifications
└── README.md           # Project documentation
```

## 📊 Key Features & Results
1.  **Automated ETL**: Handles dirty data (hourly rates, currency, missing values) automatically.
2.  **Deep Analytics**: Insights into top-paying roles (ML Engineer leads) and in-demand skills (Python/SQL dominates).
3.  **SQL Integration**: Normalized database design for high-performance querying and reporting.
4.  **Salary Prediction**: A Random Forest model that predicts salary based on Title, Experience, and Location.

## ⚙️ How to Run
1.  **Clone the Repo**: `git clone <repo-link>`
2.  **Install Dependencies**: `pip install pandas numpy matplotlib seaborn scikit-learn`
3.  **Run ETL & ML**: Execute the scripts in the following order:
    ```bash
    python scripts/data_cleaning.py
    python scripts/eda_analysis.py
    python scripts/db_integration.py
    python scripts/model_training.py
    ```
4.  **Visualize**: Open Power BI and connect to `job_market.db` as per the `powerbi/dashboard_spec.md`.

---
**Developed by [Your Name]** - Data Analyst & ML Engineer
