# 📊 Data Analysis & Machine Learning Projects

A comprehensive portfolio of three complete end-to-end projects covering **Data Cleaning & Visualization**, **Exploratory Data Analysis (EDA)**, and **Predictive Machine Learning**.

---

## 🗂️ Projects Overview

### 1️⃣ **Data Cleaning & Visualization** (Sales Data - India Jan-Feb 2024)
- **Directory:** `sales-data-project/`
- **Dataset:** 50 Indian e-commerce sales records
- **Focus:** Data quality issues, cleaning pipeline, visual storytelling
- **Key Files:**
  - `raw_sales_data.csv` — Raw data with 12 issues
  - `cleaned_sales_data.csv` — Clean, processed dataset
  - `data_cleaning_visualization.py` — Full pipeline
  - 3 dashboard PNGs with insights
  - `README.md` — Complete documentation

### 2️⃣ **Exploratory Data Analysis (EDA)** (Student Performance - India)
- **Directory:** `eda-student-performance/`
- **Dataset:** 1,200 Indian students × 18 features
- **Focus:** Statistical analysis, correlations, behavioral patterns
- **Key Files:**
  - `students_raw.csv` — Raw dataset with missing values
  - `generate_data.py` — Dataset generation script
  - 5 visualization figures (350+ insights)
  - `README_eda.md` — Comprehensive guide

### 3️⃣ **Predictive Machine Learning** (Customer Churn - Telecom)
- **Directory:** `predictive-modeling-ml/`
- **Dataset:** 1,000 customer records × 11 features
- **Focus:** Binary classification, model comparison, performance metrics
- **Key Files:**
  - `customer_churn_raw.csv` — Raw churn dataset
  - `generate_dataset.py` — Dataset creation
  - `ml_churn_prediction.py` — Full ML pipeline
  - 5 evaluation figures (confusion matrices, ROC, feature importance)
  - `README_ml.md` — ML documentation

---

## 📊 Quick Stats

| Project | Rows | Features | Focus | Visualizations |
|---------|------|----------|-------|----------------|
| Sales | 50 | 12 | Data Cleaning | 3 dashboards |
| Students | 1,200 | 18 | Statistical Analysis | 5 figures |
| Churn | 1,000 | 11 | ML Classification | 5 evaluation plots |

---

## 🎯 Key Learnings

### Sales Data Cleaning
- ✅ Handling missing values (median/mode imputation)
- ✅ Outlier detection & correction (IQR method)
- ✅ Duplicate removal
- ✅ Feature engineering (Month extraction)
- ✅ Dark-themed dashboard design

### Student Performance EDA
- ✅ Correlation analysis (Pearson r)
- ✅ Multivariate relationships
- ✅ Interaction effects (income × school type)
- ✅ Radar chart profiling
- ✅ Heatmap visualizations

### Customer Churn ML
- ✅ Three algorithms: Logistic Regression, Decision Tree, Random Forest
- ✅ Cross-validation (StratifiedKFold)
- ✅ ROC-AUC, Precision-Recall, Confusion Matrix evaluation
- ✅ Feature importance interpretation
- ✅ Class imbalance handling

---

## ▶️ How to Use

### Install Dependencies
```bash
pip install pandas numpy matplotlib seaborn scikit-learn scipy
```

### Run Projects

**Sales Data Cleaning & Visualization:**
```bash
cd sales-data-project
python data_cleaning_visualization.py
```

**Student Performance EDA:**
```bash
cd eda-student-performance
python generate_data.py    # Optional - regenerate dataset
```

**Customer Churn ML:**
```bash
cd predictive-modeling-ml
python ml_churn_prediction.py
```

---

## 📁 Directory Structure

```
data-analysis-ml-projects/
├── sales-data-project/
│   ├── raw_sales_data.csv
│   ├── cleaned_sales_data.csv
│   ├── data_cleaning_visualization.py
│   ├── dashboard.png
│   ├── data_quality_report.png
│   ├── category_analysis.png
│   └── README.md
│
├── eda-student-performance/
│   ├── students_raw.csv
│   ├── generate_data.py
│   ├── README_eda.md
│   └── (visualization figures to be added)
│
├── predictive-modeling-ml/
│   ├── customer_churn_raw.csv
│   ├── generate_dataset.py
│   ├── ml_churn_prediction.py
│   ├── 01_eda.png
│   ├── 02_confusion_matrices.png
│   ├── 03_roc_pr_curves.png
│   ├── 04_feature_importance_comparison.png
│   ├── 05_decision_tree.png
│   └── README_ml.md
│
└── README.md (this file)
```

---

## 🔑 Key Insights by Project

### Sales Data
- **Top Category:** Electronics (₹6,33,500 revenue)
- **Top City:** Chennai
- **Avg Rating:** 4.29/5.0
- **Most Popular:** Laptop

### Student Performance
- **Study Hours:** Strongest predictor (r = +0.56)
- **Sleep Hours:** 7-8h optimal; <5h drops score ~5 pts
- **Mental Health:** "Excellent" students score 80.4 avg vs 74.8 (poor)
- **Tuition Impact:** +3-4 points advantage
- **Income Effect:** Higher income correlates with better resources

### Customer Churn
- **Best Model:** Logistic Regression (ROC-AUC: 0.6715)
- **Best Accuracy:** Random Forest (87%)
- **Churn Rate:** ~10.7% (imbalanced)
- **Key Drivers:** Tenure, contract type, support calls

---

## 🛠️ Libraries Used

| Library | Purpose |
|---------|----------|
| `pandas` | Data loading, cleaning, transformation |
| `numpy` | Numerical operations, imputation |
| `matplotlib` | Base plotting and layouts |
| `seaborn` | Statistical visualizations |
| `scikit-learn` | ML models, preprocessing, metrics |
| `scipy` | Statistical functions |

---

## 📚 Learning Path

1. **Start here:** `sales-data-project/` → Learn data cleaning fundamentals
2. **Next:** `eda-student-performance/` → Master statistical analysis
3. **Advanced:** `predictive-modeling-ml/` → Build ML models

---

## 📞 Contact & Attribution

**Author:** [Sriniveth Tharamesh](https://github.com/srinivethitharamesh207-debug)

**Date Created:** June 2024

**License:** MIT

---

*This repository represents a complete journey from raw data to predictive insights. Each project is self-contained yet builds on skills learned in the previous one.*
