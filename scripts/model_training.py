import pandas as pd
import numpy as np
import pickle
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import r2_score, mean_absolute_error
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline

def train_models():
    print("Loading data for ML...")
    df = pd.read_csv('data/cleaned_job_market_data.csv')
    
    # 1. Feature Selection
    # Target: annual_salary_avg
    # Features: job_title, experience_level, job_state, industry
    X = df[['job_title', 'experience_level', 'job_state', 'industry']]
    y = df['annual_salary_avg']
    
    # 2. Train-Test Split (80/20)
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    # 3. Preprocessing Bridge (One-Hot Encoding for categorical variables)
    categorical_features = ['job_title', 'experience_level', 'job_state', 'industry']
    preprocessor = ColumnTransformer(
        transformers=[
            ('cat', OneHotEncoder(handle_unknown='ignore'), categorical_features)
        ])
    
    # 4. Model Training: Linear Regression
    lr_pipeline = Pipeline(steps=[
        ('preprocessor', preprocessor),
        ('regressor', LinearRegression())
    ])
    
    print("Training Linear Regression...")
    lr_pipeline.fit(X_train, y_train)
    lr_pred = lr_pipeline.predict(X_test)
    lr_r2 = r2_score(y_test, lr_pred)
    lr_mae = mean_absolute_error(y_test, lr_pred)
    
    # 5. Model Training: Random Forest
    rf_pipeline = Pipeline(steps=[
        ('preprocessor', preprocessor),
        ('regressor', RandomForestRegressor(n_estimators=100, random_state=42))
    ])
    
    print("Training Random Forest...")
    rf_pipeline.fit(X_train, y_train)
    rf_pred = rf_pipeline.predict(X_test)
    rf_r2 = r2_score(y_test, rf_pred)
    rf_mae = mean_absolute_error(y_test, rf_pred)
    
    # 6. Evaluation Results
    print("\n--- MODEL PERFORMANCE ---")
    print(f"Linear Regression -> R2: {lr_r2:.4f}, MAE: {lr_mae:.2f}")
    print(f"Random Forest     -> R2: {rf_r2:.4f}, MAE: {rf_mae:.2f}")
    
    # 7. Save the Best Model
    # Usually Random Forest performs better for non-linear relationships in salary data
    best_model = rf_pipeline if rf_r2 > lr_r2 else lr_pipeline
    model_path = 'models/salary_model.pkl'
    with open(model_path, 'wb') as f:
        pickle.dump(best_model, f)
    
    print(f"\nBest model saved to {model_path}")

if __name__ == "__main__":
    train_models()
