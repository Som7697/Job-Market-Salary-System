# 🚀 How to Host Your Project Online

This project is configured to be hosted for free on **Streamlit Community Cloud**. Follow these exact steps to make your project "live" for recruiters and your portfolio.

## Step 1: Push to GitHub
1.  Create a new, public repository on [GitHub](https://github.com/new).
2.  Initialize git in your project folder:
    ```powershell
    git init
    git add .
    git commit -m "Initial commit of Job Market System"
    ```
3.  Link to your repository and push:
    ```powershell
    git remote add origin YOUR_GITHUB_REPO_URL
    git branch -M main
    git push -u origin main
    ```

## Step 2: Deploy to Streamlit Cloud
1.  Go to [share.streamlit.io](https://share.streamlit.io/).
2.  Sign in with your **GitHub account**.
3.  Click **"New app"**.
4.  Select your repository, the **main** branch, and set the Main file path to **`app.py`**.
5.  Click **"Deploy!"**.

## Step 3: Your Live URL
Once the build is complete (usually 2-3 minutes), you will get a unique URL like:
`https://your-project-name.streamlit.app/`

---

### 💡 Portfolio Enhancement Pro-Tip:
*   Add this live link to the TOP of your LinkedIn profile and your Resume.
*   Record a 30-second screen capture of you adjusting the sliders and getting a prediction to post as a video update!
