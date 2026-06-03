# 🤖 Predictive Modeling Using Machine Learning
### Customer Churn Prediction — Supervised Learning Project

A complete end-to-end machine learning pipeline covering data exploration, preprocessing, multi-model training, evaluation, and visual performance reporting.

---

## 📁 Project Structure

```
predictive-modeling-ml/
├── customer_churn_raw.csv              # Raw dataset (1000 customers, 11 features)
├── generate_dataset.py                 # Script to regenerate the raw dataset
├── ml_churn_prediction.py              # Main ML pipeline (all steps)
├── 01_eda.png                          # Exploratory Data Analysis dashboard
├── 02_confusion_matrices.png           # Confusion matrices (all 3 models)
├── 03_roc_pr_curves.png                # ROC & Precision-Recall curves
├── 04_feature_importance_comparison.png # Feature importance + model comparison
├── 05_decision_tree.png                # Decision tree structure visualization
└── README.md
```

---

## 🎯 Problem Statement

Predict whether a telecom customer will **churn** (leave the service) based on demographic and behavioral features — a classic **binary classification** task.

---

## 📊 Dataset

| Property | Value |
|---|---|
| Records | 1,000 customers |
| Features | 9 (after dropping ID) |
| Target | `Churn` (0 = No, 1 = Yes) |
| Churn Rate | ~10.7% (imbalanced) |
| Missing Values | Age (32), Support_Calls (28), Monthly_Charges (41) |

### Features Used

| Feature | Type | Description |
|---|---|---|
| Age | Numeric | Customer age |
| Gender | Categorical | Male / Female |
| Tenure_Months | Numeric | Months with the provider |
| Contract | Categorical | Month-to-Month / 1yr / 2yr |
| Internet_Service | Categorical | DSL / Fiber Optic / None |
| Payment_Method | Categorical | 4 types |
| Num_Products | Numeric | Number of subscribed products |
| Support_Calls | Numeric | Number of support calls made |
| Monthly_Charges | Numeric | Monthly bill amount |

---

## 🧹 Preprocessing Steps

1. **Missing value imputation** — Numeric columns filled with median
2. **Label Encoding** — All categorical columns encoded to integers
3. **Train/Test Split** — 80% train / 20% test with stratification
4. **Feature Scaling** — StandardScaler applied for Logistic Regression
5. **Class imbalance** — Handled via `class_weight='balanced'`

---

## 🤖 Models Trained

| Model | Key Hyperparameters |
|---|---|
| Logistic Regression | `max_iter=1000`, `class_weight='balanced'` |
| Decision Tree | `max_depth=6`, `class_weight='balanced'` |
| Random Forest | `n_estimators=200`, `max_depth=8`, `class_weight='balanced'` |

---

## 📈 Results

| Model | Accuracy | ROC-AUC | CV AUC (5-fold) |
|---|---|---|---|
| Logistic Regression | 62.00% | **0.6715** | 0.5954 ± 0.0673 |
| Decision Tree | 64.50% | 0.5505 | 0.5580 ± 0.0992 |
| Random Forest | **87.00%** | 0.5736 | 0.5632 ± 0.0792 |

> 🏆 **Best by ROC-AUC:** Logistic Regression (0.6715) — best discrimination ability  
> 🏆 **Best by Accuracy:** Random Forest (87%) — best overall correctness

---

## 📉 Visualizations

### 1. EDA Dashboard (`01_eda.png`)
- Churn distribution, Monthly charges histogram, Churn rate by contract type, Tenure distribution, Support calls vs churn, Correlation heatmap

### 2. Confusion Matrices (`02_confusion_matrices.png`)
- Side-by-side confusion matrices for all 3 models with percentages

### 3. ROC & PR Curves (`03_roc_pr_curves.png`)
- ROC curves with AUC scores and Precision-Recall curves with Average Precision

### 4. Feature Importance & Comparison (`04_feature_importance_comparison.png`)
- Top-8 features from Random Forest + grouped bar chart comparing all models

### 5. Decision Tree (`05_decision_tree.png`)
- Visual tree structure (depth=3 preview) with decision splits

---

## ▶️ How to Run

### Install dependencies
```bash
pip install pandas numpy matplotlib seaborn scikit-learn
```

### Run full ML pipeline
```bash
python ml_churn_prediction.py
```

---

## 🛠️ Libraries Used

| Library | Purpose |
|---|---|
| `pandas` | Data loading and manipulation |
| `numpy` | Numerical computing |
| `scikit-learn` | ML models, metrics, preprocessing |
| `matplotlib` | Plotting and visualization |
| `seaborn` | Statistical visualization (heatmaps) |

---

## 📚 Learning Outcomes

- ✅ Supervised learning with real-world imbalanced data
- ✅ Three ML algorithms: Logistic Regression, Decision Tree, Random Forest
- ✅ Cross-validation for robust model evaluation
- ✅ ROC-AUC, Confusion Matrix, Precision-Recall analysis
- ✅ Feature importance interpretation
- ✅ End-to-end ML pipeline from raw data to insights

---

*Project by [Sriniveth Tharamesh](https://github.com/srinivethitharamesh207-debug)*
