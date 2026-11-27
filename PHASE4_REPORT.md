# CAC Phase 4 – Real-World Deployment (Demo)

**Project:** Improving Synthetic Tabular Data Generation Using Wasserstein Generative Adversarial Networks with Gradient Penalty (WGAN-GP)  
**Student:** Frinu P Sunny  
**Register Number:** 2548018

## 1. Objective
The objective of Phase 4 is to demonstrate the trained WGAN-GP Generator through a simple interactive application. The application allows a user to generate synthetic Bank Marketing records, preview the output, inspect summaries and download the generated records as a CSV file.

## 2. Application
A Streamlit application titled **Synthetic Bank Marketing Data Generator** was developed. It loads the trained WGAN-GP Generator saved during Phase 3 and uses the corresponding experiment configuration.

## 3. Main features
- Select the number of synthetic records to generate.
- Set a random seed for repeatable generation.
- Generate records using the trained WGAN-GP Generator.
- Convert scaled numerical features back to their original units.
- Convert categorical output groups to category labels.
- Preview generated records in a table.
- Inspect numerical summaries and target-category counts.
- Download the generated records as a CSV file.

## 4. Technology stack
Python, PyTorch, Streamlit, Pandas, NumPy and Scikit-learn.

## 5. Application workflow
1. The user opens the Streamlit application.
2. The application loads the saved WGAN-GP Generator and configuration.
3. The user selects the required record count and random seed.
4. Random latent vectors are passed to the Generator.
5. Generated values are decoded into readable tabular records.
6. The application displays a preview and summary.
7. The user downloads the generated records as a CSV file.

## 6. Testing
The application should be tested by launching it locally, generating records at more than one record count, checking the preview and confirming that the CSV download opens correctly. Insert screenshots from the actual running application here.

**Testing evidence to complete after running:**  
- Screenshot 1: Application home screen.  
- Screenshot 2: Generated-record preview and summary.  
- Screenshot 3: CSV download confirmation or downloaded CSV opened in a spreadsheet.

## 7. Limitations
The application is an academic demonstration, not a production banking system. The Phase 3 evaluation identified imperfect distribution matching and limited downstream utility. Synthetic records are not guaranteed to be private, anonymous, statistically faithful or suitable for operational decisions.

## 8. Conclusion
Phase 4 packages the trained WGAN-GP Generator in an interactive Streamlit interface. The application demonstrates the end-to-end process of generating, previewing, summarising and exporting synthetic tabular records. Final deployment status and screenshots should be added only after the app has been run and tested.

## Dataset acknowledgement
Moro, S., Laureano, R., & Cortez, P. (2011). *Using Data Mining for Bank Direct Marketing: An Application of the CRISP-DM Methodology*. European Simulation and Modelling Conference, pp. 117–121. UCI Machine Learning Repository, Bank Marketing dataset.
