import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import ast
import os

# Set style
sns.set(style="whitegrid")
plt.rcParams['figure.figsize'] = (12, 8)

def perform_eda():
    print("Reading cleaned data...")
    df = pd.read_csv('data/cleaned_job_market_data.csv')
    
    # 1. Top Paying Roles
    print("Generating Top Paying Roles chart...")
    top_roles = df.groupby('job_title')['annual_salary_avg'].mean().sort_values(ascending=False).head(10)
    plt.figure()
    sns.barplot(x=top_roles.values, y=top_roles.index, palette='viridis')
    plt.title('Top 10 Highest Paying Job Roles (Average Annual Salary)', fontsize=15)
    plt.xlabel('Average Salary (USD)', fontsize=12)
    plt.ylabel('Job Title', fontsize=12)
    plt.tight_layout()
    plt.savefig('plots/top_paying_roles.png')
    
    # 2. Most In-Demand Skills
    print("Generating Skill Demand chart...")
    # Convert string representation of list back to list
    df['skills_list'] = df['skills_list'].apply(ast.literal_eval)
    all_skills = [skill for sublist in df['skills_list'] for skill in sublist]
    skill_counts = pd.Series(all_skills).value_counts().head(10)
    
    plt.figure()
    sns.barplot(x=skill_counts.values, y=skill_counts.index, palette='magma')
    plt.title('Top 10 Most In-Demand Skills', fontsize=15)
    plt.xlabel('Frequency in Job Postings', fontsize=12)
    plt.ylabel('Skill', fontsize=12)
    plt.tight_layout()
    plt.savefig('plots/top_skills.png')
    
    # 3. Location-wise Job Distribution
    print("Generating Location Distribution chart...")
    location_counts = df['job_state'].value_counts().head(10)
    plt.figure()
    plt.pie(location_counts, labels=location_counts.index, autopct='%1.1f%%', startangle=140, colors=sns.color_palette('pastel'))
    plt.title('Job distribution by Top 10 States/Regions', fontsize=15)
    plt.tight_layout()
    plt.savefig('plots/location_distribution.png')
    
    # 4. Experience vs Salary Trends
    print("Generating Salary vs Experience chart...")
    # Ensure categorical order
    exp_order = ['Junior', 'Mid', 'Senior', 'Executive']
    plt.figure()
    sns.boxplot(x='experience_level', y='annual_salary_avg', data=df, order=exp_order, palette='Set2')
    plt.title('Salary Distribution across Experience Levels', fontsize=15)
    plt.xlabel('Experience Level', fontsize=12)
    plt.ylabel('Annual Salary (USD)', fontsize=12)
    plt.tight_layout()
    plt.savefig('plots/experience_vs_salary.png')
    
    print("EDA Visualizations saved successfully in 'plots/' directory.")

if __name__ == "__main__":
    if not os.path.exists('plots'):
        os.makedirs('plots')
    perform_eda()
