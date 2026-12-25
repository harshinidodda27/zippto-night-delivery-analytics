# Zippto Night Delivery Analytics

## Project Overview
This project analyzes Zippto's 10-minute grocery delivery service during its night delivery launch (12 AM–4 AM) across four cities.

The objective is to evaluate night delivery performance, understand unit economics, measure the impact of free delivery incentives, and provide data-driven recommendations to improve profitability.

## Business Objectives
- Evaluate night delivery performance across cities.
- Analyze GMV, AOV, revenue, and contribution margin.
- Identify operational and financial challenges.
- Measure the impact of free delivery through an experiment.
- Recommend strategies for sustainable night delivery growth.

## Key Findings

- Night delivery contributed approximately 16.89% of post-launch delivered orders.
- Night AOV was ₹475.08 compared with ₹575.30 during the day.
- Night on-time delivery performance was 80.31%.
- Night repeat rate was 85.72%.
- Night variable contribution margin was ₹48.71 per order.
- After allocating fixed night operating costs, fully loaded contribution was negative at approximately ₹21.52 per order.
- Free delivery increased orders per assigned customer by approximately 14.85%, but reduced contribution margin per order.

## Experiment Analysis
The free delivery experiment compared customers assigned to a control group with customers assigned to a free delivery group.

Results indicated higher demand under free delivery, but weaker unit economics. The analysis suggests avoiding blanket free delivery and testing targeted incentives instead.

## Dashboard
The interactive dashboard includes:
- City filters
- Day/night time-band filters
- Weekly filters
- Experiment group filters
- KPI summaries
- Weekly order trends
- City-level night profitability
- Experiment performance

## Tools Used
- Python
- Pandas
- Google Colab
- Streamlit
- Data visualization
- Statistical hypothesis testing
- GitHub

## Repository Contents
- `app.py` — Streamlit dashboard application
- `README.md` — Project documentation

**Note:** The underlying customer-level datasets are not included in this public repository to protect data privacy. The dashboard currently uses local CSV files in the Colab environment.

## Business Recommendation
Continue night delivery while improving contribution economics. Avoid blanket free delivery and test targeted discounts, minimum basket values, and delivery pricing strategies.

---
**Project:** Zippto Night Delivery Analytics  
**Focus:** Business Analytics | Unit Economics | Experimentation | Dashboarding
