"""Generate Indian Students Academic Performance & Lifestyle dataset."""
import pandas as pd
import numpy as np

np.random.seed(2024)
n = 1200

# Demographics
age        = np.random.randint(17, 25, n)
gender     = np.random.choice(['Male','Female'], n, p=[0.52,0.48])
state      = np.random.choice(['Tamil Nadu','Maharashtra','Karnataka','Delhi','West Bengal',
                                'Uttar Pradesh','Gujarat','Rajasthan'], n,
                               p=[0.18,0.16,0.14,0.12,0.10,0.12,0.10,0.08])
stream     = np.random.choice(['Science','Commerce','Arts'], n, p=[0.45,0.35,0.20])
school_type= np.random.choice(['Government','Private','Semi-Private'], n, p=[0.40,0.45,0.15])

# Study habits
study_hrs  = np.round(np.random.normal(5.2, 1.8, n).clip(1, 12), 1)
sleep_hrs  = np.round(np.random.normal(7.1, 1.2, n).clip(4, 10), 1)
screen_hrs = np.round(np.random.normal(4.5, 1.5, n).clip(0.5, 10), 1)
tuition    = np.random.choice(['Yes','No'], n, p=[0.58, 0.42])
library_visits = np.random.randint(0, 15, n)

# Socioeconomic
family_income = np.random.choice(['<2L','2–5L','5–10L','>10L'], n, p=[0.22,0.35,0.28,0.15])
parent_edu    = np.random.choice(['Below 10th','10th–12th','Graduate','Post-Graduate'], n,
                                  p=[0.15,0.30,0.35,0.20])
siblings      = np.random.randint(0, 5, n)

# Health & well-being
stress_level  = np.random.choice(['Low','Medium','High'], n, p=[0.25,0.45,0.30])
exercise      = np.random.choice(['Never','1-2x/week','3-5x/week','Daily'], n,
                                  p=[0.20,0.35,0.30,0.15])
mental_health = np.random.choice(['Poor','Fair','Good','Excellent'], n,
                                  p=[0.12,0.28,0.38,0.22])

# Score computation
base  = 55
score = (base
         + study_hrs * 2.8
         - screen_hrs * 1.2
         + (tuition=='Yes') * 4
         + (school_type=='Private') * 3.5
         + (parent_edu=='Post-Graduate') * 4
         + (parent_edu=='Graduate') * 2
         + (stress_level=='Low') * 3
         - (stress_level=='High') * 4
         + library_visits * 0.5
         + sleep_hrs * 0.8
         - (sleep_hrs < 6) * 5
         + (exercise=='Daily') * 2
         + np.random.normal(0, 5, n))

score = np.round(score.clip(30, 100), 1)
grade = pd.cut(score, bins=[0,40,55,65,75,85,100],
               labels=['F','D','C','B','A','A+'])

df = pd.DataFrame({
    'StudentID'    : [f'STU{2024+i:04d}' for i in range(n)],
    'Age'          : age,
    'Gender'       : gender,
    'State'        : state,
    'Stream'       : stream,
    'School_Type'  : school_type,
    'Study_Hours'  : study_hrs,
    'Sleep_Hours'  : sleep_hrs,
    'Screen_Hours' : screen_hrs,
    'Tuition'      : tuition,
    'Library_Visits': library_visits,
    'Family_Income' : family_income,
    'Parent_Education': parent_edu,
    'Siblings'     : siblings,
    'Stress_Level' : stress_level,
    'Exercise'     : exercise,
    'Mental_Health': mental_health,
    'Score'        : score,
    'Grade'        : grade.astype(str),
})

# Inject missing values
for col, rate in [('Study_Hours',0.02),('Sleep_Hours',0.02),('Screen_Hours',0.02),
                  ('Library_Visits',0.03),('Mental_Health',0.03),('Parent_Education',0.02)]:
    mask = np.random.rand(n) < rate
    df.loc[mask, col] = np.nan

df.to_csv('students_raw.csv', index=False)
print(f"✅ Dataset: {df.shape}  |  Score range: {df.Score.min():.1f}–{df.Score.max():.1f}")
print(df['Grade'].value_counts().sort_index())
