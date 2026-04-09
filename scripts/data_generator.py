import pandas as pd
import numpy as np
import random

def generate_raw_data(num_records=1000):
    job_titles = ['Data Scientist', 'Data Analyst', 'Machine Learning Engineer', 'Software Engineer', 'Data Engineer', 'Business Intelligence Analyst', 'Product Manager']
    locations = ['New York, NY', 'San Francisco, CA', 'Remote', 'Austin, TX', 'Chicago, IL', 'Seattle, WA', 'NY', 'California']
    exp_levels = ['Junior', 'Mid', 'Senior', 'Executive']
    company_sizes = ['Small', 'Medium', 'Enterprise']
    industries = ['Tech', 'Finance', 'Healthcare', 'Retail', 'Education']
    skills_pool = ['Python', 'SQL', 'R', 'Java', 'Spark', 'Tableau', 'Power BI', 'AWS', 'Docker', 'Kubernetes', 'Pandas', 'Scikit-learn', 'PyTorch']

    data = []
    for _ in range(num_records):
        title = random.choice(job_titles)
        loc = random.choice(locations)
        exp = random.choice(exp_levels)
        size = random.choice(company_sizes)
        ind = random.choice(industries)
        
        # Salary estimate with some dirty formatting
        base = random.randint(60, 180)
        spread = random.randint(10, 40)
        salary_type = random.random()
        if salary_type < 0.1:
            salary = f"${base}k - ${base+spread}k"
        elif salary_type < 0.2:
            salary = f"£{base-20}k - £{base+spread-20}k" # Currency issue
        elif salary_type < 0.3:
            salary = f"{base*1000} - {(base+spread)*1000}"
        elif salary_type < 0.4:
            salary = f"${base/20} per hour" # Hourly issue
        else:
            salary = f"${base}k-${base+spread}k (Glassdoor est.)"

        # Skills as a nested string
        skills = ", ".join(random.sample(skills_pool, random.randint(2, 5)))
        
        # Random missing values
        rating = random.choice([random.uniform(1, 5), -1, np.nan])
        
        data.append([title, salary, loc, exp, size, ind, skills, rating])

    # Add some duplicates
    df = pd.DataFrame(data, columns=['job_title', 'salary_estimate', 'location', 'experience_level', 'company_size', 'industry', 'skills', 'rating'])
    duplicates = df.sample(10)
    df = pd.concat([df, duplicates], ignore_index=True)
    
    # Save to CSV
    df.to_csv('data/raw_job_market_data.csv', index=False)
    print(f"Generated {len(df)} records in data/raw_job_market_data.csv")

if __name__ == "__main__":
    generate_raw_data(2000)
