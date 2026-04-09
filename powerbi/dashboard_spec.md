# Power BI Dashboard Specification
## Project: Job Market Analysis & Salary Prediction

### 1. Data Connection Guide
To connect your SQL database to Power BI:
1.  Open Power BI Desktop.
2.  Click **Get Data** > **SQL Server** (or **PostgreSQL** if using that).
3.  Enter your **Server Address** and **Database Name** (`job_market`).
4.  Select **Import Mode** for better performance.
5.  In the Navigator, select the `jobs` and `job_skills` tables.
6.  Go to the **Model View** and ensure a 1-to-many relationship exists from `jobs[job_id]` to `job_skills[job_id]`.

### 2. KPI Definitions (DAX)
Create the following measures in Power BI:
-   **Total Job Count** = `COUNT(jobs[job_id])`
-   **Avg Salary** = `AVERAGE(jobs[annual_salary_avg])`
-   **Top Skill Count** = `MAXX(VALUES(job_skills[skill]), CALCULATE(COUNT(job_skills[skill])))`
-   **High Pay Benchmark** = `CALCULATE([Avg Salary], jobs[experience_level] = "Senior")`

### 3. Visual Layout & Charts
#### Header Section:
-   **Logo/Title**: "Job Market Intelligence 2024"
-   **Slicers**: Industry, State, Experience Level (placed at the top for interaction).

#### KPI Cards (Row 1):
-   **Avg Salary (USD)**: Big font, centered.
-   **Total Job Postings**: Displays the volume of data.
-   **Most Frequent Skill**: Shows the current "king" skill based on slicers.

#### Main Charts (Row 2):
-   **Top 10 Roles by Pay (Clustered Bar Chart)**:
    -   Axis: `job_title`
    -   Value: `Avg Salary`
-   **Job Distribution by State (Map or Treemap)**:
    -   Location: `job_state`
    -   Size: `Job Count`

#### Skill Analysis (Row 3):
-   **Skill Demand (Stacked Bar Chart)**:
    -   Axis: `skill`
    -   Value: `Count of Skill`
-   **Salary Trend vs Experience (Box Plot or Line Chart)**:
    -   Axis: `experience_level`
    -   Value: `Avg Salary`

### 4. Designing Aesthetics
-   **Theme**: Use the "High Contrast" or "Executive" dark theme.
-   **Colors**: 
    -   High Salary: Emerald Green (#2ECC71)
    -   Low Salary: Soft Red (#E74C3C)
    -   Primary: Slate Blue (#34495E)
-   **Interactivity**: Enable "Cross-filtering" so that clicking a specific Industry updates the Skill Demand chart.
