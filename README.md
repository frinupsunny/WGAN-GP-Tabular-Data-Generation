# WGAN-GP Synthetic Bank Marketing Data Generator

**CAC Project – Phase 4: Real-World Deployment (Demo)**

This repository contains a Streamlit demonstration for the WGAN-GP model trained in Phase 3 of the project:

> Improving Synthetic Tabular Data Generation Using Wasserstein Generative Adversarial Networks with Gradient Penalty (WGAN-GP)

## What the application does

- Loads the trained WGAN-GP Generator.
- Generates synthetic Bank Marketing records from random latent noise.
- Converts numeric features back to their original units using the training-split scaler.
- Converts generated categorical one-hot groups into category labels.
- Displays a preview, numerical summaries and target-category counts.
- Allows generated records to be downloaded as a CSV file.

This is an academic prototype. Generated records are artificial and must not be interpreted as real customers. Synthetic generation does not guarantee privacy, statistical fidelity or suitability for operational banking decisions.

## Project structure

```text
CAC_GAN_WGAN_GP_Phase4/
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── experiment_config.json
├── bank-full.csv
├── models/
│   └── wgan_gp_generator.pth
└── results/
    ├── distribution_metrics.csv
    ├── downstream_utility.csv
    ├── training_curves.png
    ├── distribution_age.png
    ├── distribution_balance.png
    ├── distribution_day.png
    └── distribution_duration.png
```

## Run locally

Python 3.10 or later is recommended.

### 1. Create and activate a virtual environment

Windows PowerShell:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Start Streamlit

```bash
streamlit run app.py
```

The app will open in your browser, usually at `http://localhost:8501`.

## Deploy using Streamlit Community Cloud

1. Push this repository to GitHub.
2. Sign in to Streamlit Community Cloud using your GitHub account.
3. Choose **Create app** and select this repository.
4. Set the main file path to `app.py`.
5. Deploy the application.

The repository includes the trained model and public UCI dataset required by the app. Check the repository's file sizes and hosting limits before deployment.

## Model and preprocessing details

The app uses the WGAN-GP Generator architecture and dimensions recorded in `experiment_config.json`. The scaler is refitted using the same 80:20 stratified training split and seed (42) as the Phase 3 notebook, so inverse scaling follows the experiment's preprocessing approach.

## Phase 3 experiment summary

The supplied Phase 3 run trained Vanilla GAN and WGAN-GP for 50 epochs. Recorded training times were approximately 47.73 seconds and 126.20 seconds respectively. The evaluation CSV files are included under `results/`.

The evaluation showed mixed distribution results. WGAN-GP had lower values on three of the four reported distribution-difference measures, but its downstream utility was limited. Vanilla GAN generated only one target class in the supplied run, so the downstream classifier could not be fitted. These limitations are retained rather than hidden.

## Dataset acknowledgement

Bank Marketing dataset, UCI Machine Learning Repository. Dataset description cites:

Moro, S., Laureano, R., & Cortez, P. (2011). *Using Data Mining for Bank Direct Marketing: An Application of the CRISP-DM Methodology*. Proceedings of the European Simulation and Modelling Conference, pp. 117–121.

Dataset page: https://archive.ics.uci.edu/dataset/222/bank+marketing

## Authors

Frinu P Sunny  
M.Sc. Statistics and Data Science
