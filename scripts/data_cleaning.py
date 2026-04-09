import pandas as pd
import numpy as np
import re

def clean_salary(salary):
    """
    Standardizes salary strings into a single annual numeric value.
    Handles 'k' suffix, ranges, and hourly rates.
    """
    if pd.isna(salary) or salary == '':
        return np.nan
    
    salary = salary.lower().replace('$', '').replace(',', '')
    
    # Handle hourly
    if 'per hour' in salary:
        hourly_val = re.findall(r'\d+\.?\d*', salary)
        if hourly_val:
            return float(hourly_val[0]) * 40 * 52 # 40 hrs/week, 52 weeks/year
    
    # Handle ranges and 'k'
    salary = salary.replace('k', '000')
    nums = re.findall(r'\d+', salary)
    
    if len(nums) >= 2:
        return (float(nums[0]) + float(nums[1])) / 2
    elif len(nums) == 1:
        return float(nums[0])
    return np.nan

def clean_data():
    print("Loading data...")
    df = pd.read_csv('data/raw_job_market_data.csv')
    
    # 1. Remove Duplicates
    initial_shape = df.shape
    df.drop_duplicates(inplace=True)
    print(f"Removed {initial_shape[0] - df.shape[0]} duplicates.")
    
    # 2. Handle Missing Values
    # Replace -1 in rating with NaN, then fill with median
    df['rating'] = df['rating'].replace(-1, np.nan)
    df['rating'] = df['rating'].fillna(df['rating'].median())
    
    # Drop rows where critical info is missing (if any)
    df.dropna(subset=['job_title', 'salary_estimate'], inplace=True)
    
    # 3. Standardize Salary
    print("Cleaning salaries...")
    df['annual_salary_avg'] = df['salary_estimate'].apply(clean_salary)
    
    # 4. Clean Location (Extract State)
    # handles 'New York, NY' -> 'NY', 'NY' -> 'NY', 'Remote' -> 'Remote'
    df['job_state'] = df['location'].apply(lambda x: x.split(',')[-1].strip() if ',' in x else x)
    # Optional: Mapping full names to abbreviations
    state_map = {'California': 'CA', 'New York': 'NY', 'Texas': 'TX'}
    df['job_state'] = df['job_state'].replace(state_map)
    
    # 5. Extract and Clean Skills
    # Flatten skills to lowercase and remove spaces
    df['skills_list'] = df['skills'].apply(lambda x: [s.strip().lower() for s in str(x).split(',')] if pd.notna(x) else [])
    
    # 6. Final Polish
    # Convert Experience Level to categorical to ensure order later
    exp_order = ['Junior', 'Mid', 'Senior', 'Executive']
    df['experience_level'] = pd.Categorical(df['experience_level'], categories=exp_order, ordered=True)
    
    # Save Cleaned Data
    df.to_csv('data/cleaned_job_market_data.csv', index=False)
    print("Cleaned data saved to data/cleaned_job_market_data.csv")
    print(df.head())

if __name__ == "__main__":
    clean_data()
