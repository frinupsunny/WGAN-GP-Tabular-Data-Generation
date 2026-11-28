# Improving Synthetic Tabular Data Generation Using WGAN-GP

An academic project exploring and implementing synthetic tabular data generation using Generative Adversarial Networks (GANs) and Wasserstein GAN with Gradient Penalty (WGAN-GP), based on the UCI Bank Marketing dataset.

## Project Overview

This project investigates generative models for producing synthetic tabular data. It examines the limitations of conventional GAN training and implements WGAN-GP as an alternative approach.

The project progresses through four phases, from comparative research and bottleneck identification to model implementation, evaluation, and interactive application development.

A Streamlit application is also provided to generate, preview, explore, and download synthetic Bank Marketing records using the trained WGAN-GP generator.

## Project Objectives

- Study different generative approaches for tabular data.
- Identify training challenges in conventional GANs.
- Implement and compare Vanilla GAN and WGAN-GP.
- Evaluate the quality and usefulness of generated synthetic data.
- Develop an interactive application using the trained WGAN-GP generator.

## Project Phases

### Phase 1 – Comparative Study

- Studied GANs, Variational Autoencoders (VAEs), Transformers, and Diffusion Models.
- Compared their approaches to synthetic data generation.
- Selected GAN-based generation for implementation.

### Phase 2 – Bottleneck Identification

- Identified training instability as a challenge in traditional GANs.
- Examined limitations of conventional GAN training.
- Proposed WGAN-GP as the selected approach to investigate.

### Phase 3 – Implementation and Evaluation

- Implemented Vanilla GAN and WGAN-GP using the UCI Bank Marketing dataset.
- Trained both models for 50 epochs.
- Evaluated generated data using distribution similarity metrics and downstream predictive utility.
- Compared numerical and categorical feature distributions.
- Documented the strengths and limitations of both models.

### Phase 4 – Application Development

- Developed an interactive Streamlit application.
- Integrated the trained WGAN-GP generator.
- Added controls for synthetic record generation and random seed selection.
- Implemented generated-data preview and numerical summaries.
- Added target distribution and selected-feature visualizations.
- Provided CSV download functionality.

## Dataset

**UCI Bank Marketing Dataset**

- Original records: 45,211
- Features: 17
- Missing values: None
- Data types: Numerical and categorical

The dataset contains information related to bank marketing campaigns and customer characteristics.

Dataset source: [UCI Machine Learning Repository – Bank Marketing](https://archive.ics.uci.edu/dataset/222/bank+marketing)

## Model Configuration

| Parameter | Value |
|---|---:|
| Models | Vanilla GAN and WGAN-GP |
| Training epochs | 50 |
| Batch size | 256 |
| Input noise dimension | 64 |
| Output feature dimension | 53 |
| WGAN-GP critic iterations | 3 |
| Gradient penalty coefficient | 10 |

## Experimental Evaluation

The Phase 3 experiments produced mixed results:

- WGAN-GP achieved a lower average numerical KS statistic than Vanilla GAN.
- WGAN-GP achieved a lower categorical frequency difference.
- WGAN-GP achieved a lower numerical standard deviation difference.
- Vanilla GAN achieved a slightly lower numerical mean difference.
- Vanilla GAN experienced target-class collapse, preventing the planned downstream Logistic Regression evaluation.
- WGAN-GP showed limited downstream predictive utility.

These findings indicate that WGAN-GP performed better on several distribution-related measures, but did not outperform Vanilla GAN on every metric. Further improvements are required to enhance synthetic-data quality and utility.

## Streamlit Application

The application provides the following features:

- Configurable synthetic record generation.
- Random seed selection.
- Generated-data preview.
- Numerical feature summary.
- Target distribution visualization.
- Selected numerical feature visualization.
- CSV download of generated records.

The application is an academic prototype. Generated records should not be treated as real customer information or assumed to be privacy-safe.

## Technologies Used

- Python
- PyTorch
- Streamlit
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- Google Colab

## Repository Structure

```text
CAC_Project/
│
├── Phase1/
│   └── Phase1_Report.pdf
│
├── Phase2/
│   └── Phase2_Report.pdf
│
├── Phase3/
│   ├── bank/
│   ├── model/
│   ├── CAC_Phase3.ipynb
│   ├── Phase3_Report.pdf
│   └── results/
│
├── Phase4/
│   ├── CAC_Phase4_Final_Academic_Report.docx
│   ├── Application_Screenshots/
│   └── Generated_Output/
│
├── models/
├── app.py
├── bank-full.csv
├── experiment_config.json
├── requirements.txt
├── .gitignore
└── README.md
```

*The folder names and filenames above are representative. Adjust them to match the actual files in the repository.*

## Run the Application Locally

### 1. Clone the repository

```bash
git clone https://github.com/frinupsunny/WGAN-GP-Tabular-Data-Generation.git
```

### 2. Navigate to the project directory

```bash
cd WGAN-GP-Tabular-Data-Generation
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the environment (Windows PowerShell)

```powershell
.\.venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the Streamlit application

```bash
streamlit run app.py
```

Open the local address displayed in the terminal, usually:

`http://localhost:8501`

## Limitations

- Generated records may not fully reproduce the original dataset's statistical properties.
- Target-class imbalance may affect downstream analytical usefulness.
- Some generated numerical values may require domain-specific validation.
- Distribution similarity does not guarantee downstream predictive utility.
- Synthetic data generation does not automatically guarantee privacy protection.

## Future Enhancements

- Improve distribution fidelity and downstream utility.
- Introduce domain-aware validation and post-processing.
- Improve representation of minority target classes.
- Conduct formal privacy-risk evaluation.
- Explore additional generative model architectures.
- Consider hosted deployment after further testing.

## References

1. Gulrajani, I., Ahmed, F., Arjovsky, M., Dumoulin, V., & Courville, A. (2017). Improved Training of Wasserstein GANs. *Advances in Neural Information Processing Systems, 30*. https://papers.nips.cc/paper/7159-improved-training-of-wasserstein-gans

2. Moro, S., Cortez, P., & Rita, P. (2014). A data-driven approach to predict the success of bank telemarketing. *Decision Support Systems, 62*, 22–31. https://doi.org/10.1016/j.dss.2014.03.001

3. UCI Machine Learning Repository. Bank Marketing Dataset. https://archive.ics.uci.edu/dataset/222/bank+marketing

## Author

**Frinu P. Sunny**  
M.Sc. Statistics and Data Science

GitHub: https://github.com/frinupsunny
