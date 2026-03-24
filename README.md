# Titanic EDA — Exploratory Data Analysis

Exploratory data analysis on the Titanic dataset to uncover survival patterns across gender, passenger class, age, family size, and embarkation point.

---

## Problem

What factors determined whether a passenger survived the Titanic disaster? This project cleans the raw dataset, engineers features, and extracts meaningful survival insights through structured analysis.

---

## Dataset

- **Source:** [Kaggle Titanic Dataset](https://www.kaggle.com/c/titanic/data)
- **Size:** 891 rows × 12 columns
- **Target variable:** `Survived` (0 = No, 1 = Yes)

---

## Project Structure

```
pandas-eda/
├── data/
│   ├── raw/titanic.csv          # Original dataset
│   └── processed/titanic_clean.csv  # Cleaned output
├── src/
│   └── eda_toolkit/
│       ├── analysis.py          # All groupby analysis functions
│       ├── data_loader.py       # load_data() and clean_data()
│       └── main.py              # Pipeline controller
├── requirements.txt
└── README.md
```

---

## Approach

### 1. Data Cleaning
- Dropped `Cabin` column (687/891 values missing — not recoverable)
- Filled `Age` nulls with **median** (robust to outliers)
- Filled `Embarked` nulls with **mode** (2 missing values)

### 2. Feature Engineering
- Created `FamilySize = SibSp + Parch + 1`
- Binned `Age` into groups: Child / Teen / Young Adult / Adult / Senior

### 3. Analysis
- Survival rate by: Gender, Passenger Class, Age Group, Embarkation Point, Family Size

---

## Results

| Analysis | Key Finding |
|----------|------------|
| Gender | Women survived 74% vs men 19% |
| Passenger Class | 1st class 63% vs 3rd class 24% |
| Age Group | Children survived most (58%) |
| Family Size | Small families (2–4) survived more than solo travelers |
| Embarkation | Cherbourg passengers had highest survival rate (55%) |

---

## Error Analysis

**Where the analysis has limits:**

- `Age` had 177 missing values (20% of dataset) — median fill introduces bias for children vs adults
- `FamilySize` groups above 4 have very small sample sizes — results unreliable for large families
- `Embarked` correlation with survival likely reflects class distribution at each port, not the port itself

---

## How to Run

```bash
# Clone the repo
git clone https://github.com/yourusername/pandas-eda.git
cd pandas-eda

# Create virtual environment
python -m venv .venv
.venv\Scripts\activate  # Windows

# Install dependencies
pip install -r requirements.txt

# Run the pipeline
python src/eda_toolkit/main.py
```

Output: analysis printed to terminal + cleaned CSV saved to `data/processed/titanic_clean.csv`

---

## Tech Stack

- Python 3.12
- pandas
- Modular project structure (loader / analysis / controller separation)

---

## Key Learnings

- Cleaning order matters — always clean before analysing
- Feature engineering (FamilySize) reveals patterns invisible in raw columns
- Groupby + mean is a simple but powerful survival analysis tool
- 20% missing Age values is a real data quality problem, not just a tutorial step