# Phase 4 Deployment and GitHub Submission Checklist

## Local test
1. Open this folder in VS Code.
2. Open Terminal in the project folder.
3. Run `python -m venv .venv`
4. Activate: `.venv\\Scripts\\Activate.ps1` (PowerShell)
5. Run `pip install -r requirements.txt`
6. Run `streamlit run app.py`
7. Generate a small batch, preview it and test CSV download.
8. Take screenshots of the running application for the Phase 4 report.

## GitHub submission
Create a new **public** GitHub repository named `CAC-GAN-WGAN-GP-Project` (or another name you prefer). Do not upload `.venv` or secrets.

Run these commands from this folder:

```bash
git init
git add .
git commit -m "Complete CAC GAN WGAN-GP project with Streamlit demo"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/CAC-GAN-WGAN-GP-Project.git
git push -u origin main
```

Replace `YOUR-USERNAME` with your actual GitHub username. If GitHub asks you to authenticate, complete the browser sign-in.

## Streamlit Cloud
1. Open https://share.streamlit.io/
2. Sign in with GitHub.
3. Select **New app**.
4. Choose the repository and `main` branch.
5. Main file path: `app.py`.
6. Click Deploy.

## Before submission
- Verify the GitHub repository opens in an incognito/private browser.
- Verify README includes the project description, run steps, dataset citation and limitations.
- If deployed, paste the live Streamlit URL into the README and Phase 4 report.
- Include screenshots of the app, preview and CSV download in the Phase 4 report.
- Do not claim the app is publicly deployed until the live URL has been tested.
