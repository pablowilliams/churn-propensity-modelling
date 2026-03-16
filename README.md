# Churn Propensity Modelling

## Why This Project Matters

Most churn models are evaluated on accuracy or F1-score, but these metrics say nothing about the question a retention team actually needs answered: *which customers should we call first?* A model that achieves 80% accuracy while scattering its correct predictions uniformly across the risk spectrum is operationally useless compared to one that concentrates churners into the top deciles, even if the latter has a lower headline accuracy.

This project builds an end-to-end churn propensity pipeline using the IBM Telco Customer Churn dataset. The goal is not merely binary classification but **risk-ranked targeting**: producing calibrated probability estimates that allow a retention team to maximise the number of churners intercepted per dollar of outreach spend. The key finding is that the top 20% of risk-ranked customers capture approximately 55% of all churners, enabling a targeted campaign that is roughly three times more efficient than untargeted outreach.

---

## Project Overview

**Dataset**: IBM Telco Customer Churn (7,043 customers, 21 raw features)
**Target**: Binary churn indicator (26.5% positive rate)
**Primary Metric**: AUC-ROC, supplemented by cumulative lift and calibration analysis
**Research Question**: How effectively can ensemble models concentrate churners into the highest-risk deciles for targeted retention?

---

## Quick Start

```bash
# Clone and install
git clone https://github.com/pablowilliams/churn-propensity-modelling.git
cd churn-propensity-modelling
pip install -r requirements.txt

# Run the full pipeline
jupyter notebook ChurnPropensityModelling.ipynb
```

**Note**: The notebook downloads the dataset automatically from IBM's public GitHub repository on first run. All outputs are saved from the final execution.

---

## What I Did and Why

### The Problem

In telecommunications, customer acquisition costs five to seven times more than retention. Yet most churn models are evaluated with metrics that do not translate into actionable deployment guidance. A retention team with a limited budget needs a ranking, not a label. This project frames churn prediction as a ranking and calibration problem rather than a pure classification task.

### The Approach

I engineered six features beyond the raw dataset to capture business-relevant patterns:

| Feature | What It Captures |
|---------|-----------------|
| **AvgMonthlySpend** | Normalised spending intensity (TotalCharges / tenure) |
| **TenureBucket** | Non-linear early-churn vulnerability (5 lifecycle bins) |
| **NumServices** | Engagement depth via service bundling count |
| **HighValue** | Top-quartile spenders with 24+ months tenure |
| **Vulnerable** | Month-to-month contracts with zero optional services |
| **ChargePerService** | Perceived value for money proxy |

I trained and tuned three models via 5-fold stratified cross-validation optimising AUC-ROC:

| Model | Type | Key Hyperparameters |
|-------|------|-------------------|
| **Logistic Regression** | Linear baseline | L1/L2 regularisation, balanced class weights |
| **Random Forest** | Bagging ensemble | 200-400 trees, depth 8-16, balanced weights |
| **XGBoost** | Boosting ensemble | 200-400 rounds, depth 4-8, LR 0.01-0.1 |

---

## Key Results

### Test Set Performance

| Model | AUC-ROC | Avg Precision | Brier Score | Recall | F1-Score |
|-------|---------|--------------|-------------|--------|----------|
| Logistic Regression | 0.845 | 0.653 | 0.165 | 79.7% | 0.623 |
| Random Forest | 0.847 | 0.657 | **0.157** | 77.5% | 0.630 |
| **XGBoost** | **0.847** | **0.660** | 0.163 | **80.0%** | 0.624 |

### What The Numbers Mean

The performance gap between models is less than 0.003 AUC-ROC, suggesting that the feature engineering and evaluation framework contribute more to practical value than the algorithm choice. The more important finding is in the lift analysis: all models achieve approximately 2.7x lift in the top two deciles, meaning a targeted campaign reaching 20% of customers intercepts over half of all churners.

### ROC Curves

<p align="center">
  <img src="figures/roc_curves.png" width="500"/>
</p>

### Feature Importance

<p align="center">
  <img src="figures/feature_importance.png" width="600"/>
</p>

Contract type, tenure, and monthly charges dominate the signal. Among the engineered features, NumServices and ChargePerService both rank in the top 15, indicating that the feature engineering captured patterns beyond the raw feature space.

### Cumulative Lift and Gain

<p align="center">
  <img src="figures/lift_gain_chart.png" width="700"/>
</p>

### Confusion Matrices

<p align="center">
  <img src="figures/confusion_matrices.png" width="700"/>
</p>

### Calibration

<p align="center">
  <img src="figures/calibration_curves.png" width="500"/>
</p>

Random Forest produces the best-calibrated probabilities (Brier = 0.157), consistent with the known property that bagging ensembles calibrate better out-of-the-box than boosting methods.

---

## What Went Wrong

The most significant limitation is the cross-sectional nature of the dataset. Real churn propensity evolves over time in response to service interactions, billing events, and competitor offers. The features available here capture a snapshot, not a trajectory. A production deployment would benefit substantially from temporal usage features (call volume trends, data consumption slopes, complaint frequency trajectories) that this dataset simply does not contain.

The binary churn label also conflates voluntary attrition (dissatisfied customers actively leaving) with involuntary churn (payment failure). These have fundamentally different causes and require different interventions, but the model cannot distinguish between them.

---

## Project Structure

```
churn-propensity-modelling/
  ChurnPropensityModelling.ipynb    # End-to-end pipeline (full EDA, 3 models, business evaluation)
  requirements.txt                  # Python 3.10+ dependencies
  paper/
    report.pdf                      # 4,000-word academic paper with embedded figures
    generate_paper.py               # Paper generation script
  figures/                          # 10 auto-generated PNGs
    churn_distribution.png
    numerical_distributions.png
    correlation_heatmap.png
    churn_rate_by_category.png
    roc_curves.png
    confusion_matrices.png
    feature_importance.png
    lift_gain_chart.png
    calibration_curves.png
    decile_analysis.png
  tables/
    model_comparison.csv
  data/
    raw/
      Telco-Customer-Churn.csv      # IBM Telco dataset (auto-downloaded)
```

---

## References

- Chen, T., & Guestrin, C. (2016). XGBoost: A scalable tree boosting system. *KDD*.
- Vafeiadis, T., et al. (2015). A comparison of machine learning techniques for customer churn prediction. *Simulation Modelling Practice and Theory*, 55, 1-9.
- Verbeke, W., et al. (2012). New insights into churn prediction in the telecommunication sector. *European Journal of Operational Research*, 218(1), 211-229.
