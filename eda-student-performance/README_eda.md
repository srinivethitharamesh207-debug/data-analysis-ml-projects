# 🔍 Exploratory Data Analysis (EDA) Project
### Indian Students Academic Performance & Lifestyle Analysis

A structured, end-to-end EDA project uncovering patterns, correlations, and key influencing factors behind student academic performance using Python.

---

## 📁 Project Structure

```
eda-student-performance/
├── students_raw.csv          # Raw dataset (1,200 students × 18 features)
├── generate_data.py          # Script to regenerate the dataset
├── eda_analysis.py           # Full EDA pipeline (cleaning → stats → visuals)
├── fig1_overview.png         # Overview Dashboard
├── fig2_habits.png           # Study Habits & Lifestyle
├── fig3_socioeconomic.png    # Socioeconomic Factors & Wellbeing
├── fig4_correlation.png      # Correlation Analysis & Statistics
├── fig5_deep_dive.png        # Grade Profiles & Key Patterns
└── README.md
```

---

## 🎯 Objective

Analyse the academic performance of 1,200 Indian students to:
- Understand how **study habits** (hours, tuition, library visits) affect scores
- Examine the impact of **socioeconomic factors** (income, parent education)
- Investigate **health & wellbeing** (stress, sleep, exercise, mental health)
- Identify the **top correlates** of academic success

---

## 📊 Dataset Overview

| Property | Value |
|---|---|
| Records | 1,200 students |
| Features | 18 (demographics, habits, socioeconomic, wellbeing) |
| Target | `Score` (30–100) and `Grade` (D → A+) |
| Missing Values | ~2–3% in 6 columns (imputed with median/mode) |

### Feature Summary

| Category | Features |
|---|---|
| Demographics | Age, Gender, State, Stream, School Type |
| Study Habits | Study Hours, Tuition, Library Visits, Screen Hours |
| Wellbeing | Sleep Hours, Exercise, Stress Level, Mental Health |
| Socioeconomic | Family Income, Parent Education, Siblings |
| Target | Score, Grade |

---

## 🧹 Data Cleaning

| Issue | Columns Affected | Fix |
|---|---|---|
| Missing numeric values | Study/Sleep/Screen Hours, Library Visits | Median imputation |
| Missing categorical values | Mental Health, Parent Education | Mode imputation |
| No duplicates | — | Verified clean |

---

## 📈 Visualizations (5 Figures × 6 Panels Each)

### Fig 1 — Overview Dashboard
- Score distribution with mean/median lines
- Grade donut chart (D → A+)
- Stream-wise average score
- Violin plot: Gender × Score
- Boxplot: School Type × Score
- State-wise average score (horizontal bar)

### Fig 2 — Study Habits & Lifestyle
- Scatter: Study Hours vs Score (regression line, r = +0.56)
- Scatter: Screen Hours vs Score (negative correlation)
- Binned avg score by Sleep Hours bucket
- KDE comparison: Tuition vs No Tuition
- Error bar: Library Visits → Score (95% CI)
- Exercise frequency → Score

### Fig 3 — Socioeconomic Factors
- Family Income → Avg Score
- Parent Education → Avg Score
- Stress Level × Score (boxplot)
- Mental Health → Avg Score
- Siblings → Score (bubble size = count)
- Stacked grade distribution by income band (%)

### Fig 4 — Correlation & Statistics
- Pearson correlation heatmap (all numeric features)
- Top correlates with Score (signed bar chart)
- Scatter: Study vs Screen Hours (coloured by grade)
- Descriptive statistics table
- KDE of Score by Academic Stream

### Fig 5 — Grade Profiles & Patterns
- Radar chart: Grade profiles (D vs B vs A+)
- Top-10 feature correlations with Score
- Heatmap: Stress × Sleep → Avg Score
- Line: Study Hours × Tuition interaction
- Grouped bar: Income × School Type → Score
- Heatmap: Mental Health × Stress → Score

---

## 🔑 Key Insights

| Insight | Finding |
|---|---|
| 📚 Study Hours | Strongest predictor (r ≈ +0.56); every extra hour ≈ +2.8 points |
| 📱 Screen Hours | Negatively correlated; distracts from study time |
| 😴 Sleep | 7–8 hours yields peak performance; less than 5h drops score ~5 pts |
| 🏫 School Type | Private schools score ~3.5 pts higher on average |
| 💰 Income | Higher income → better resources → higher score |
| 👨‍👩‍🎓 Parent Education | Post-graduate parents correlate with +4 pts over baseline |
| 😰 Stress | High-stress students score ~7 pts below low-stress peers |
| 🧠 Mental Health | "Excellent" mental health correlates with highest avg score |
| 🏃 Exercise | Daily exercise students outperform sedentary ones by ~2 pts |
| 📖 Library Visits | Consistent positive trend: more visits → higher score |

---

## ▶️ How to Run

```bash
pip install pandas numpy matplotlib seaborn scipy
python generate_data.py   # optional — dataset already included
python eda_analysis.py    # generates all 5 figures
```

---

## 🛠️ Libraries Used

| Library | Purpose |
|---|---|
| `pandas` | Data loading, cleaning, groupby analysis |
| `numpy` | Numerical operations, binning |
| `matplotlib` | All chart rendering and layout |
| `seaborn` | Heatmaps and statistical plots |
| `scipy.stats` | Pearson correlation, KDE, linear regression |

---

## 📚 Learning Outcomes

- ✅ Statistical summaries and descriptive analytics
- ✅ Univariate, bivariate, and multivariate analysis
- ✅ Correlation analysis (Pearson r, heatmaps)
- ✅ Handling missing values (median/mode imputation)
- ✅ Data storytelling with structured visual reports
- ✅ Interaction effect analysis (income × school, stress × sleep)
- ✅ Radar chart profiling for group comparisons

---

*Project by [Sriniveth Tharamesh](https://github.com/srinivethitharamesh207-debug)*
