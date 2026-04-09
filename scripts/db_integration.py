import pandas as pd
import sqlite3
import ast
import os

def integrate_sql():
    print("Connecting to database...")
    db_path = 'job_market.db'
    if os.path.exists(db_path):
        os.remove(db_path) # Clean start
        
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # 1. Initialize Tables from schema.sql
    with open('sql/schema.sql', 'r') as f:
        sql_script = f.read()
        cursor.executescript(sql_script)
    
    # 2. Load and Prepare Data
    df = pd.read_csv('data/cleaned_job_market_data.csv')
    df['skills_list'] = df['skills_list'].apply(ast.literal_eval)
    
    # 3. Prepare Jobs data for insertion
    # Ensure columns match schema (except those auto-assigned)
    # The 'job_id' is AUTOINCREMENT in schema, so we don't insert it.
    insert_jobs_query = """
    INSERT INTO jobs (job_title, salary_estimate, location, experience_level, company_size, industry, rating, annual_salary_avg, job_state)
    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?);
    """
    
    jobs_to_insert = df[['job_title', 'salary_estimate', 'location', 'experience_level', 'company_size', 'industry', 'rating', 'annual_salary_avg', 'job_state']].values.tolist()
    cursor.executemany(insert_jobs_query, jobs_to_insert)
    conn.commit()
    
    # 4. Insert into 'job_skills' table
    # We need to get the job_id assigned by the DB
    cursor.execute("SELECT job_id, job_title FROM jobs")
    job_map = {row[1]: row[0] for row in cursor.fetchall()} # This assumes unique title/row order
    # Better: use the order of insertion if row_id is sequential
    
    cursor.execute("SELECT job_id FROM jobs ORDER BY job_id ASC")
    job_ids = [row[0] for row in cursor.fetchall()]
    
    skill_data = []
    for i, (idx, row) in enumerate(df.iterrows()):
        current_job_id = job_ids[i]
        for skill in row['skills_list']:
            skill_data.append((current_job_id, skill))
            
    cursor.executemany("INSERT INTO job_skills (job_id, skill) VALUES (?, ?)", skill_data)
    conn.commit()
    print("Data successfully loaded into SQL tables.")
    
    # 5. Run Advanced Queries
    print("\n--- QUERY 1: Average Salary per Role ---")
    query1 = """
    SELECT job_title, ROUND(AVG(annual_salary_avg), 2) as avg_salary
    FROM jobs
    GROUP BY job_title
    ORDER BY avg_salary DESC;
    """
    res1 = pd.read_sql_query(query1, conn)
    print(res1)
    
    print("\n--- QUERY 2: Top Industries Hiring ---")
    query2 = """
    SELECT industry, COUNT(*) as job_count, ROUND(AVG(annual_salary_avg), 2) as avg_salary
    FROM jobs
    GROUP BY industry
    ORDER BY job_count DESC
    LIMIT 5;
    """
    res2 = pd.read_sql_query(query2, conn)
    print(res2)
    
    print("\n--- QUERY 3: Skill Demand and Pay Correlation ---")
    # Note: Use s.job_id = j.job_id
    query3 = """
    SELECT s.skill, COUNT(s.job_id) as demand, ROUND(AVG(j.annual_salary_avg), 2) as avg_skill_salary
    FROM job_skills s
    JOIN jobs j ON s.job_id = j.job_id
    GROUP BY s.skill
    HAVING demand > 5
    ORDER BY avg_skill_salary DESC
    LIMIT 10;
    """
    res3 = pd.read_sql_query(query3, conn)
    print(res3)
    
    conn.close()

if __name__ == "__main__":
    integrate_sql()
