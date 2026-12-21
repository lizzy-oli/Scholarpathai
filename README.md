# ScholarPath AI 🎓

A modern, responsive scholarship intelligence platform and application tracking dashboard built with **Python Flask, HTML5, CSS3, and JavaScript**. Styled in a premium **emerald-green, crisp white, and deep navy** design.

Ready for local development on **macOS (Apple Silicon M1/M2/M3/M4)** and cloud production deployment on **[Render](https://render.com/)**.

---

## 🌐 Deploying Online to Render (Step-by-Step)

Follow these steps to deploy ScholarPath AI online on Render's free tier.

### Step 1: Push Code to GitHub

Open Terminal on your Mac and run the following commands:

```bash
cd ~/Downloads/Scholarpathai

# 1. Initialize git repository (if not already done)
git init

# 2. Add all project files (safe: .gitignore automatically excludes secrets and .venv)
git add .

# 3. Create initial commit
git commit -m "Deploy ScholarPath AI to Render"

# 4. Set default branch to main
git branch -M main

# 5. Link your GitHub repository (replace with your repo URL)
# Example: git remote add origin https://github.com/<your-username>/scholarpathai.git
git remote add origin <YOUR_GITHUB_REPOSITORY_URL>

# 6. Push code to GitHub
git push -u origin main
```

---

### Step 2: Create a Web Service on Render

1. Log in to your [Render Dashboard](https://dashboard.render.com/).
2. Click **New +** in the top-right corner and select **Web Service**.
3. Choose **Build and deploy from a Git repository**.
4. Connect your GitHub account and select your **`scholarpathai`** repository.
5. Configure the service settings:
   - **Name:** `scholarpath-ai` (or any custom name)
   - **Region:** Choose the region closest to your users (e.g., *Singapore*, *Frankfurt*, *Oregon*)
   - **Branch:** `main`
   - **Root Directory:** *(leave blank)*
   - **Runtime:** `Python 3`
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `gunicorn app:app`
   - **Instance Type:** `Free`

---

### Step 3: Configure Environment Variables

In the **Environment Variables** section on Render, add:

| Key | Value | Purpose |
| :--- | :--- | :--- |
| `PYTHON_VERSION` | `3.13.0` | Ensures Python 3.13 is used by Render build image |
| `SECRET_KEY` | *(Click "Generate" or paste a random string)* | Encrypts user session cookies securely |
| `FLASK_ENV` | `production` | Runs Flask in production mode |

*(Note: Render automatically injects the `PORT` variable. The app binds to `0.0.0.0:$PORT` automatically).*

---

### Step 4: Persistent Storage for SQLite (Optional & Recommended)

By default, Render's Free tier uses an ephemeral filesystem (the SQLite database resets when the free instance sleeps or redeploys).

To keep student profiles and tracked applications permanently stored:
1. In your Render Web Service dashboard, navigate to the **Disks** tab.
2. Click **Add Disk**:
   - **Name:** `scholarpath_data`
   - **Mount Path:** `/var/data`
   - **Size:** `1 GB` (or smallest available)
3. In the **Environment** tab, add one variable:
   - `DATA_DIR` = `/var/data`
4. Click **Save Changes**.

ScholarPath AI will automatically detect `DATA_DIR=/var/data` and store `scholarpath.db` on your persistent disk!

---

### Step 5: Automatic Render Blueprint (Alternative 1-Click Method)

This repository includes a [`render.yaml`](render.yaml) file. You can also deploy via Blueprints:
1. Go to [Render Blueprints](https://dashboard.render.com/blueprints).
2. Click **New Blueprint Instance**.
3. Select this repository. Render will automatically read `render.yaml`, configure Gunicorn, set up the health check (`/health`), and generate a secure `SECRET_KEY` for you.

---

### Step 6: Verify Your Live Deployment

Once Render finishes building:
- Open your live Render URL (e.g., `https://scholarpath-ai.onrender.com`).
- Check the health check endpoint: `https://scholarpath-ai.onrender.com/health`.
  Expected JSON response:
  ```json
  {
    "status": "healthy",
    "app": "ScholarPath AI",
    "catalog_count": 12,
    "environment": "production"
  }
  ```

---

## 💻 Local MacBook M4 Setup & Testing

### Option 1: Run with Production Server (Gunicorn)
To test how the app runs in production before deploying to Render:

```bash
cd ~/Downloads/Scholarpathai
source .venv/bin/activate
gunicorn app:app --bind 0.0.0.0:5000
```
Open `http://127.0.0.1:5000` in your browser.

### Option 2: Standard Local Development
```bash
cd ~/Downloads/Scholarpathai
source .venv/bin/activate
python app.py
```
*Automatically finds an available port and opens your browser.*

### Option 3: Double-Click macOS Launcher
In macOS Finder, navigate to `Downloads/Scholarpathai` and double-click [`start_mac.command`](start_mac.command).

---

## 🔒 Security & Data Privacy

1. **Zero Hardcoded Secrets:** `SECRET_KEY` is loaded from environment variables with a cryptographically secure fallback (`secrets.token_hex(32)`).
2. **Git Protection:** The included [`.gitignore`](.gitignore) blocks `.venv`, `__pycache__`, local `.db` files, and `.env` files from being pushed to public repositories.
3. **Transparent Demonstration Data:** All demonstration scholarships reference authentic public notifications (NSP, AICTE, DST INSPIRE, Reliance Foundation, Chevening, DAAD) with official verification URLs.

---

## 📁 Repository Structure

```text
Scholarpathai/
├── app.py                     # Main Flask web application, WSGI entrypoint & routes
├── database.py                # SQLite database with persistent disk support (DATA_DIR)
├── scholarships_data.py       # Verified sample scholarship catalog with official portal links
├── eligibility_engine.py      # Rule-based eligibility & match scoring engine
├── requirements.txt           # Production dependencies (Flask, Gunicorn, Werkzeug)
├── render.yaml                # Render Blueprint infrastructure-as-code specification
├── .gitignore                 # Excludes venv, pycache, local sqlite db, and secrets
├── .env.example               # Template for environment variables
├── start_mac.command          # macOS double-click launcher
├── README.md                  # Complete deployment & local instructions
├── static/
│   ├── css/style.css          # Responsive Emerald-Green, Navy & White styling
│   └── js/main.js             # Live search, filters, AJAX bookmarking & modals
└── templates/
    ├── base.html              # Responsive layout with sidebar and topbar
    ├── dashboard.html         # Dashboard with statistics and recommendations
    ├── scholarships.html      # Catalog search with real-time multi-criteria filters
    ├── scholarship_detail.html# Full criteria details and official application portal link
    ├── eligibility.html       # Transparent eligibility checker with gap explanation
    ├── profile.html           # Student profile editor (SQLite persistent storage)
    ├── tracker.html           # Application tracker with pipeline status pills & notes
    └── sources.html           # Directory of official government and foundation portals
```
