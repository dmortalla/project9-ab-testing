# Setup Guide: A/B Testing & Statistical Inference

## Prerequisites
- PostgreSQL database (e.g., Neon.tech or ElephantSQL)
- Power BI or Tableau
- GitHub account

## Steps
1. Place dataset in `data/ab_test_results.csv`.
2. Add PostgreSQL connection string to GitHub Secrets as `POSTGRES_URL`.
3. Run ETL locally or via scheduled GitHub Action.
4. Connect Power BI to PostgreSQL table `ab_test_summary`.
5. Publish report and embed in Hostinger.
