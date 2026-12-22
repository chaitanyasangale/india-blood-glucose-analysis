# Blood Glucose Indicators and Regional Health Disparities in India

**A statistical and computational analysis of NFHS-5 and NFHS-6 data**

[Research Report](India-Blood-Sugar.pdf) | [Python Analysis](analyse.py) | [Dataset](indicators.csv) | [Results](results.csv)

---

## Project Overview

This project investigates regional variations in elevated blood glucose and blood sugar medication use across India using publicly available National Family Health Survey (NFHS) data.

The analysis explores geographical disparities, urban–rural differences and the ability of statistical models to estimate regional health indicators.

## Research Objectives

- Examine changes in blood glucose indicators between 2019–21 and 2023–24.
- Compare health indicators across 35 Indian states and union territories.
- Investigate urban–rural disparities.
- Evaluate Maharashtra's performance against national estimates.
- Assess statistical models using cross-validation.

## Key Findings

| Population | NFHS-5 (2019–21) | NFHS-6 (2023–24) | Change |
|---|---:|---:|---:|
| India — Women | 13.5% | 17.8% | +4.3 pp |
| India — Men | 15.6% | 20.9% | +5.3 pp |
| Maharashtra — Women | 12.4% | 16.0% | +3.6 pp |
| Maharashtra — Men | 13.6% | 17.7% | +4.1 pp |

*pp = percentage points.*

## Regional Data Visualisation

![Regional Blood Glucose Analysis](comparison.svg)

## Technologies and Methods

- Python 3.10+
- Exploratory Data Analysis
- Data Validation and Cleaning
- Linear Regression
- Leave-One-Region-Out Cross-Validation
- Mean Absolute Error (MAE)
- SVG Data Visualisation

## Model Evaluation

| Statistical Method | Women MAE | Men MAE |
|---|---:|---:|
| Previous survey estimate | 3.90 | 4.71 |
| Median change adjustment | 2.51 | 3.36 |
| Linear regression | 2.46 | 3.29 |

Lower MAE indicates better estimation accuracy. Errors are expressed in percentage points.

## Repository Structure

| File | Description |
|---|---|
| `analyse.py` | Python analysis and statistical modelling |
| `indicators.csv` | Source data extracted from official fact sheets |
| `results.csv` | Calculated results and model estimates |
| `comparison.svg` | Regional comparison visualisation |
| `India-Blood-Sugar.pdf` | Detailed research report |
| `README.md` | Project documentation |

## How to Run

Clone the repository and execute the analysis:

```bash
git clone https://github.com/chaitanyasangale/india-blood-glucose-analysis.git
cd india-blood-glucose-analysis
python analyse.py
```

The analysis uses Python's standard library and requires no external dependencies.

## Data Source

International Institute for Population Sciences (IIPS), Mumbai.

National Family Health Survey (NFHS-6), 2023–24, published May 2026.

[Official Government of India Fact Sheets](https://nhm.gov.in/New-Update-2025-26/NFHS-6-factsheet.pdf)

Indicators 80 and 83.

## Limitations

- The dataset contains aggregate regional estimates.
- The population includes individuals aged 15 years and above.
- The indicator measures random blood sugar above 140 mg/dL or medication use.
- The analysis cannot establish individual diabetes diagnoses or causal relationships.
- The statistical models estimate held-out regional values and do not predict future disease risk.
- Manipur was outside the survey coverage.

## Author

**Chaitanya Sangale**

B.Tech Bioengineering  
D Y Patil International University, Pune, India

[LinkedIn](https://www.linkedin.com/in/chaitanya-sangale04/) | [GitHub](https://github.com/chaitanyasangale)

---

*This educational portfolio project was developed with AI assistance for programming, statistical analysis and documentation. It is intended for academic learning and research exploration.*
