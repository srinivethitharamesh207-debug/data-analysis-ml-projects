# 📊 Data Cleaning & Visualization Project

A complete end-to-end data pipeline project using Python — covering raw data ingestion, cleaning, preprocessing, and insightful visual storytelling.

## 🗂️ Project Structure

```
data-cleaning-visualization/
├── raw_sales_data.csv              # Raw dataset (50 orders, India sales Jan–Feb 2024)
├── cleaned_sales_data.csv          # Cleaned & processed dataset
├── data_cleaning_visualization.py  # Main Python script
├── dashboard.png                   # Main Sales Dashboard (6-panel)
├── data_quality_report.png         # Data Quality & Heatmap
├── category_analysis.png           # Category Deep Dive
└── README.md
```

## 📁 Dataset Description

**Raw Dataset:** `raw_sales_data.csv`  
50 rows × 12 columns of simulated Indian e-commerce sales data.

| Column | Description |
|---|---|
| Order_ID | Unique order identifier |
| Customer_Name | Name of the customer |
| Age | Customer age (has missing values) |
| Gender | Male / Female (has missing values) |
| City | City of order |
| Category | Electronics, Clothing, Home, Beauty |
| Product | Specific product name |
| Quantity | Number of units ordered |
| Unit_Price | Price per unit (₹) |
| Total_Price | Total bill (has outlier values) |
| Order_Date | Date of order |
| Rating | Product rating (1–5) |

## 🧹 Data Cleaning Steps

### Issues Found & Fixed

| Issue | Count | Fix Applied |
|---|---|---|
| Missing `Age` values | 2 | Filled with **median age** (35) |
| Missing `Gender` values | 2 | Filled with **mode** (Male) |
| Outlier `Total_Price` (Order 1031: ₹9,99,999) | 1 | Recalculated as `Quantity × Unit_Price` |
| Duplicate rows | 2 | Removed |

### Code Highlights

```python
# Fill missing Age with median
df['Age'].fillna(df['Age'].median(), inplace=True)

# Fill missing Gender with mode
df['Gender'].fillna(df['Gender'].mode()[0], inplace=True)

# Detect outliers using IQR
Q1 = df['Total_Price'].quantile(0.25)
Q3 = df['Total_Price'].quantile(0.75)
IQR = Q3 - Q1
outlier_mask = (df['Total_Price'] < Q1 - 1.5*IQR) | (df['Total_Price'] > Q3 + 1.5*IQR)

# Fix outlier: recalculate correct Total_Price
df.loc[outlier_mask, 'Total_Price'] = df.loc[outlier_mask, 'Quantity'] * df.loc[outlier_mask, 'Unit_Price']
```

## 📈 Visualizations

### 1. Sales Dashboard (`dashboard.png`)
Six-panel dark-theme dashboard:
- **Revenue by Category** — Bar chart showing Electronics dominates
- **Orders by Gender** — Pie chart split
- **Monthly Revenue Trend** — Line chart with fill area
- **Top 5 Cities by Revenue** — Horizontal bar chart
- **Rating Distribution** — Histogram with mean line
- **Age vs Purchase Amount** — Scatter plot by category

### 2. Data Quality Report (`data_quality_report.png`)
- Issues found and fixed (bar chart)
- Average rating heatmap by Category × Gender

### 3. Category Analysis (`category_analysis.png`)
- Number of orders per category
- Average order value per category

## 🔍 Key Insights

| Insight | Value |
|---|---|
| 💰 Total Revenue | ₹7,98,150 |
| 🏆 Top Category | Electronics (₹6,33,500) |
| 🏙️ Top City | Chennai |
| ⭐ Avg Rating | 4.29 / 5.0 |
| 📦 Most Popular Product | Laptop |
| 👥 Total Orders (clean) | 50 |

## ▶️ How to Run

### Requirements
```bash
pip install pandas matplotlib seaborn numpy
```

### Run
```bash
python data_cleaning_visualization.py
```

This will:
1. Load `raw_sales_data.csv`
2. Detect and report data quality issues
3. Clean and preprocess the data
4. Export `cleaned_sales_data.csv`
5. Generate 3 visualization PNG files

## 🛠️ Libraries Used

| Library | Purpose |
|---|---|
| `pandas` | Data loading, cleaning, transformation |
| `numpy` | Numerical operations, outlier detection |
| `matplotlib` | Base charting and figure layout |
| `seaborn` | Statistical plots and heatmaps |

## 📚 Learning Outcomes

- ✅ Handling missing values (median/mode imputation)
- ✅ Detecting and fixing outliers (IQR method)
- ✅ Removing duplicate rows
- ✅ Data type conversion (dates)
- ✅ Feature engineering (`Month`, `Month_Num`)
- ✅ Creating multi-panel dashboards
- ✅ Data storytelling with visual design

---

*Project by [Sriniveth Tharamesh](https://github.com/srinivethitharamesh207-debug)*
