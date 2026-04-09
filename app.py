import streamlit as st
import pandas as pd
import pickle
import os
from PIL import Image

# 1. Page Configuration
st.set_page_config(page_title="Salary Predictor Pro", layout="wide")

# 2. Hero Section
st.title("🚀 Job Market Analysis & Salary Prediction System")
st.markdown("""
Welcome to the interactive dashboard. This tool uses a **Random Forest** model 
trained on thousands of job postings to predict your potential market value.
""")

# 3. Load Data & Model
@st.cache_resource
def load_assets():
    df = pd.read_csv('data/cleaned_job_market_data.csv')
    with open('models/salary_model.pkl', 'rb') as f:
        model = pickle.load(f)
    return df, model

try:
    df, model = load_assets()
except Exception as e:
    st.error(f"Error loading assets: {e}. Please ensure you've run the training script first.")
    st.stop()

# 4. Sidebar Inputs
st.sidebar.header("🔍 Input Your Details")
job_title = st.sidebar.selectbox("Job Title", df['job_title'].unique())
location = st.sidebar.selectbox("Location (State)", df['job_state'].unique())
experience = st.sidebar.selectbox("Experience Level", ['Junior', 'Mid', 'Senior', 'Executive'])
industry = st.sidebar.selectbox("Industry", df['industry'].unique())

# 5. Prediction Logic
if st.sidebar.button("Predict Salary"):
    # Create input dataframe for the model
    input_data = pd.DataFrame([[job_title, experience, location, industry]], 
                              columns=['job_title', 'experience_level', 'job_state', 'industry'])
    
    prediction = model.predict(input_data)[0]
    
    st.header(f"💰 Predicted Annual Salary: **${prediction:,.0f}**")
    st.progress(min(int(prediction/200000 * 100), 100))
    
    # Show Skill Insights
    st.subheader(f"💡 Recommended Skills for {job_title}")
    # Logic: Get unique skills for this job title from our cleaned data
    # (Simplified: just show most frequent skills for that title)
    relevant_jobs = df[df['job_title'] == job_title]
    all_skills = []
    import ast
    for s in relevant_jobs['skills_list']:
        all_skills.extend(ast.literal_eval(s))
    
    top_skills = pd.Series(all_skills).value_counts().head(5).index.tolist()
    st.write(", ".join([s.title() for s in top_skills]))

# 6. Data Insights Section
st.divider()
st.header("📊 Market Insights")
col1, col2 = st.columns(2)

with col1:
    st.subheader("Top Paying Roles")
    if os.path.exists('plots/top_paying_roles.png'):
        st.image('plots/top_paying_roles.png')

with col2:
    st.subheader("Regional Distribution")
    if os.path.exists('plots/location_distribution.png'):
        st.image('plots/location_distribution.png')

tab1, tab2 = st.tabs(["Skill Demand", "Experience vs Salary"])
with tab1:
    if os.path.exists('plots/top_skills.png'):
        st.image('plots/top_skills.png')
with tab2:
    if os.path.exists('plots/experience_vs_salary.png'):
        st.image('plots/experience_vs_salary.png')

st.markdown("---")
st.caption("Developed by Antigravity AI | Portfolio Submission 2024")
