# SentiScope
An NLP web app that labels reviews as positive, negative or neutral using VADER.
Developed by **Sahil Rai**.

## 1. Run on your computer
Install Python 3.12 and Git, open a terminal in this folder, then:

    python -m venv venv
    venv\Scripts\activate          (Mac/Linux: source venv/bin/activate)
    pip install -r requirements.txt
    python app.py

Open http://127.0.0.1:5000

## 2. Upload to GitHub
Create a new empty repository named `sentiscope` on github.com, then:

    git init
    git add .
    git commit -m "SentiScope by Sahil Rai"
    git branch -M main
    git remote add origin https://github.com/YOUR_USERNAME/sentiscope.git
    git push -u origin main

## 3. Deploy on Render
1. Sign in at render.com with GitHub.
2. Choose New > Web Service and select the `sentiscope` repository.
3. Set Language: Python 3, Branch: main.
4. Build Command: `pip install -r requirements.txt`
5. Start Command: `gunicorn app:app`
6. Pick the Free instance type and deploy.
7. Open the onrender.com link shown when the deploy finishes.

## Update the site
    git add .
    git commit -m "Describe the change"
    git push

Render redeploys automatically.

## Common problems
- Build fails: check that requirements.txt is in the repository root.
- "Application failed to respond": check the Start Command.
- First visit is slow: free services sleep when idle.
