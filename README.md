HEAD
# sfvc-attention-span-study
Research paper on Impact of Social media platform on youth and college going students

# Impact of Short-Form Social Media Content on Attention Span Among University Students

**Author:** Harsh Vig  
**Course:** COOP-2 (22CS421) — Semester 8  
**University:** Chitkara University Institute of Engineering and Technology, Rajpura, Punjab, India  
**Email:** harsh1628.be22@chitkara.edu.in  
**Date:** April 2026

---

## About

This repository contains the complete research project investigating the relationship between short-form social media content (SFVC) consumption and self-reported attention span among 64 undergraduate students at Chitkara University, India. The study uses a structured online survey and analyzes the data through descriptive statistics and Pearson correlation analysis.

### Key Findings

- **r = −0.538 (p < 0.001):** Moderate negative correlation between daily SFVC use and sustained focus duration
- **64.1%** of students report frequent multitasking during academic activities
- **55.6%** acknowledged a noticeable decline in their attention span
- High-use students (>2 hrs/day) scored **40% lower** on focus duration compared to low-use students (<1 hr/day)
- Instagram Reels (67.2%) and YouTube Shorts (54.7%) are the dominant platforms

---

## Repository Structure

```
├── README.md                          ← You are here
├── paper/
│   └── Research_Paper.docx            ← Full research paper (IEEE format)
├── data/
│   └── survey_responses.xlsx          ← Raw survey dataset (n=64, 26 variables)
├── analysis/
│   ├── analysis.py                    ← Python script reproducing all results
│   └── figures/                       ← Generated charts (7 figures)
│       ├── fig1_platform_usage.png
│       ├── fig2_daily_usage.png
│       ├── fig3_correlation_scatter.png
│       ├── fig4_attention_indicators.png
│       ├── fig5_time_of_day.png
│       ├── fig6_gender_comparison.png
│       └── fig7_app_opens.png
└── questionnaire/
    └── survey_instrument.md           ← Full questionnaire used in the study
```

---

## How to Run the Analysis

### Prerequisites

- Python 3.8+
- Required packages: `pandas`, `numpy`, `matplotlib`, `seaborn`, `scipy`, `openpyxl`

### Setup

```bash
# Clone the repository
git clone https://github.com/harshvigggg/sfvc-attention-span-study
cd sfvc-attention-span

# Install dependencies
pip install pandas numpy matplotlib seaborn scipy openpyxl

# Run the full analysis
python analysis/analysis.py
```

### What the Script Does

Running `analysis.py` reproduces every statistic, table, and figure reported in the paper:

| Section | Output |
|---------|--------|
| Demographic Profile | Sample composition by age, gender, year, field |
| Platform Usage (Fig. 1) | Bar chart of platform distribution |
| Daily Usage (Fig. 2, 5, 7) | Pie chart, time-of-day bar, app opens frequency |
| Attention Indicators (Fig. 4) | Descriptive stats (Table II) + bar chart |
| Correlation Analysis (Fig. 3) | Pearson r values (Table III) + scatter plot |
| Low vs High Usage (Table IV) | Group means comparison |
| Gender Analysis (Fig. 6) | Grouped bar chart of male vs female scores |
| Behavioral Indicators (Table V) | Multitasking frequency + reduction attempts |
| Qualitative Responses | Sample open-ended comments |

All figures are saved to `analysis/figures/`.

---

## Survey Instrument

The questionnaire consisted of 21 items in four sections:

1. **Demographics** — Age, gender, academic year, field of study
2. **SFVC Usage Patterns** — Platform preference, daily duration (5-point scale), time of day, app open frequency
3. **Attention Assessment** — 10 Likert-scale items (1 = Strongly Disagree to 5 = Strongly Agree) covering focus duration, difficulty concentrating, attention decrease, academic impact, etc.
4. **Behavioral Indicators** — Multitasking frequency, phone separation, reduction attempts, open-ended reflection

Data was collected via Google Forms during February–March 2026 from undergraduate students across engineering, BCA, MBBS, commerce, pharmacy, and agriculture programmes.

---

## Methodology

- **Design:** Cross-sectional, quantitative survey
- **Sample:** 64 undergraduates (35F, 29M; age 17–24; M = 20.1)
- **Analysis:** Descriptive statistics, Pearson correlation, between-group comparison (low-use vs high-use)
- **Theoretical Framework:** Cognitive Load Theory (Sweller, 2020) + Hebb's Arousal Theory

---

## Conference Submission

This paper has been submitted to the **International Conference on Recent Challenges in Engineering and Technology (ICRCET 2026)**, Bangalore, India (April 22–23, 2026).

---

## License

This project is part of academic coursework at Chitkara University. The dataset is anonymized and contains no personally identifiable information.
>>>>>>> a19b312 (Initial commit: SFVC attention span research project)
