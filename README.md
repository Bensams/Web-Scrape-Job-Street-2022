# 🇵🇭 Philippine IT Job Market Trend Analysis (2022)

A web scraping simulation project that analyzes **Philippine IT job market trends** using data modeled after [JobStreet Philippines](https://www.jobstreet.com.ph/) listings from January–December 2022.

> **Academic Project** — built for a school course on Web Scraping & Data Analysis.

---

## 📋 Table of Contents

- [Overview](#overview)
- [Dataset](#dataset)
- [Features](#features)
- [Tech Stack](#tech-stack)
- [Installation](#installation)
- [Usage](#usage)
- [Output](#output)
- [Visualizations](#visualizations)
- [Project Structure](#project-structure)
- [License](#license)

---

## Overview

This project demonstrates an **ethical web scraping workflow** targeting JobStreet Philippines. Because historical 2022 listings are no longer available on the live site, the script generates a **realistic synthetic dataset** that mirrors actual Philippine IT hiring trends observed during 2022, then performs data cleaning, analysis, and visualization.

---

## Dataset

The generated dataset contains **120 job listings** with the following fields:

| Field | Description |
|---|---|
| Job Title | IT role (e.g., Software Engineer, Data Analyst) |
| Company | Philippine-based or multinational employer |
| Job Description | Short summary of the role |
| Required Skills | Comma-separated technical keywords |
| Posting Date | Date between Jan 2022 – Dec 2022 |
| Job Location | Philippine city (Metro Manila, Cebu, Davao, etc.) or Remote |
| Work Arrangement | On-site, Hybrid, or Remote |

---

## Features

### A. Ethical Web Scraping Simulation
- Custom `User-Agent` header
- `robots.txt` compliance check
- Polite `time.sleep` delay between requests
- Uses `requests` + `BeautifulSoup`

### B. Synthetic Dataset Generation
- 120 realistic IT job postings
- 20 job title categories weighted by actual 2022 demand
- 25 companies inspired by real PH IT employers
- 12 Philippine locations with Metro-Manila-heavy distribution

### C. Data Cleaning Pipeline
- Duplicate removal
- Missing-value handling
- Location standardization
- Skill keyword normalization

### D. Data Analysis
1. **Top 10** most in-demand IT job titles
2. **Top 10** most required skills
3. Job location distribution across the Philippines
4. Monthly job posting trend for 2022
5. Remote vs Hybrid vs On-site work arrangement breakdown

### E. Visualizations (Matplotlib)
- Bar chart — Top job titles
- Horizontal bar chart — Top skills
- Pie chart — Location distribution
- Line chart — Monthly posting trend

---

## Tech Stack

| Tool | Purpose |
|---|---|
| Python 3 | Core language |
| requests | HTTP requests |
| BeautifulSoup4 | HTML parsing |
| pandas | Data manipulation & cleaning |
| matplotlib | Data visualization |

---

## Installation

```bash
# Clone the repository
git clone https://github.com/Bensams/Web-Scrape-Job-Street-2022.git
cd Web-Scrape-Job-Street-2022

# Install dependencies
pip install requests beautifulsoup4 pandas matplotlib
```

---

## Usage

```bash
python jobstreet_scraper_2022.py
```

The script will:
1. Simulate an ethical scraping connection to JobStreet PH
2. Generate 120 synthetic job listings
3. Clean and standardize the dataset
4. Print analysis results to the console
5. Save charts and the cleaned CSV to the project directory

---

## Output

| File | Description |
|---|---|
| `jobstreet_ph_2022_cleaned.csv` | Cleaned dataset (120 rows × 8 columns) |
| `chart_top_job_titles.png` | Bar chart of top 10 IT job titles |
| `chart_top_skills.png` | Horizontal bar chart of top 10 skills |
| `chart_location_distribution.png` | Pie chart of job locations |
| `chart_monthly_trend.png` | Line chart of monthly posting volume |

---

## Visualizations

### Top 10 IT Job Titles
![Top Job Titles](chart_top_job_titles.png)

### Top 10 Required Skills
![Top Skills](chart_top_skills.png)

### Job Location Distribution
![Location Distribution](chart_location_distribution.png)

### Monthly Job Posting Trend
![Monthly Trend](chart_monthly_trend.png)

---

## Project Structure

```
Web-Scrape-Job-Street-2022/
├── jobstreet_scraper_2022.py          # Main Python script
├── jobstreet_ph_2022_cleaned.csv      # Cleaned dataset output
├── chart_top_job_titles.png           # Bar chart
├── chart_top_skills.png               # Horizontal bar chart
├── chart_location_distribution.png    # Pie chart
├── chart_monthly_trend.png            # Line chart
└── README.md                          # This file
```

---

## License

This project is for **academic and educational purposes only**.
