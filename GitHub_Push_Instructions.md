# 🚀 How to Push This Project to GitHub

## Step 1 — Create GitHub Account (if you don't have one)
1. Go to https://github.com
2. Sign up with your email
3. Verify email

## Step 2 — Install Git (if not installed)
- **Windows**: Download from https://git-scm.com/download/win → Install
- **Mac**: Open Terminal → type `git --version` → it will prompt install
- **Linux**: `sudo apt install git`

## Step 3 — Configure Git (one time only)
Open Terminal / Command Prompt and run:
```bash
git config --global user.name "Your Name"
git config --global user.email "your@email.com"
```

## Step 4 — Create New Repository on GitHub
1. Go to https://github.com → Click **"New"** (green button)
2. Repository name: `india-retail-analytics`
3. Description: `🇮🇳 End-to-end India Retail Analytics | MySQL · Excel · Tableau · Power BI · Python`
4. Set to **Public**
5. ✅ Check "Add a README file" — NO (we already have one)
6. Click **"Create Repository"**

## Step 5 — Push Your Project Files
Open Terminal in the project folder and run these commands one by one:

```bash
# Navigate to your project folder
cd path/to/IndiaRetailAnalytics

# Initialize git
git init

# Add all files
git add .

# First commit
git commit -m "🎉 Initial commit: India Retail Analytics Project

- Added 5000-row retail dataset (2023-2024)
- MySQL Star Schema + 12 analytical queries + RFM
- Python scripts for data cleaning and Excel automation
- 7-sheet Excel workbook with charts
- Tableau dashboard guide
- Power BI guide with DAX measures
- Interactive HTML dashboard
- Complete documentation"

# Connect to your GitHub repo (replace YOUR_USERNAME)
git remote add origin https://github.com/YOUR_USERNAME/india-retail-analytics.git

# Push to GitHub
git branch -M main
git push -u origin main
```

## Step 6 — Add Topics on GitHub
After pushing:
1. Go to your repo page
2. Click the ⚙️ gear icon next to "About"
3. Add these topics:
   `data-analytics` `python` `mysql` `excel` `tableau` `power-bi` `sql` `rfm-analysis` `india` `portfolio-project` `pandas` `data-visualization`

## Step 7 — Pin Repository on Profile
1. Go to your GitHub profile page
2. Click "Customize your pins"
3. Select `india-retail-analytics`
4. Save

## Step 8 — Add Screenshots (Highly Recommended)
1. Open `dashboard/index.html` in browser
2. Take a screenshot
3. Create a `reports/` folder and add screenshots there
4. Update README.md to reference the images:
   ```markdown
   ![Dashboard](reports/dashboard_screenshot.png)
   ```

---

## 🌐 After GitHub — Add to LinkedIn

1. Go to LinkedIn profile
2. Click **"Add profile section"** → **"Projects"**
3. Fill in:
   - **Project name**: India Retail Sales Analytics (2023–2024)
   - **Associated with**: [Your current/recent position or education]
   - **Start/End date**: [Current month/year]
   - **Project URL**: Your GitHub link
   - **Description**: Copy from `docs/LinkedIn_Resume_Content.md`

---

That's it! Your project will be live on GitHub 🎉
