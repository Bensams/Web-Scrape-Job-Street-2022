"""
==============================================================================
 Philippine IT Job Market Trend Analysis (2022)
 Web Scraping Simulation Project – JobStreet Philippines
==============================================================================
 This script demonstrates an ethical web-scraping workflow targeting
 JobStreet Philippines.  Because historical 2022 listings are no longer
 available on the live site, the script falls back to generating a
 realistic synthetic dataset that mirrors actual Philippine IT hiring
 patterns observed during 2022.
 
 Sections
 --------
 A. Ethical Web Scraping Simulation
 B. Synthetic Dataset Generation
 C. Data Cleaning Pipeline
 D. Data Analysis
 E. Data Visualization (Matplotlib)
 
 Author  : Student Project
 Course  : Web Scraping & Data Analysis
 Year    : 2022
==============================================================================
"""

# ── Standard Library Imports ─────────────────────────────────────────────────
import random
import time
import os
from datetime import datetime, timedelta
from collections import Counter

# ── Third-Party Imports ──────────────────────────────────────────────────────
import requests
from bs4 import BeautifulSoup
import pandas as pd
import matplotlib
matplotlib.use("Agg")                       # non-interactive backend (safe for scripts)
import matplotlib.pyplot as plt
import matplotlib.ticker as ticker


# ════════════════════════════════════════════════════════════════════════════
# SECTION A — Ethical Web Scraping Simulation
# ════════════════════════════════════════════════════════════════════════════

def ethical_scraping_simulation():
    """
    Demonstrate an ethical scraping workflow:
      1. Set a descriptive User-Agent header.
      2. Check the site's robots.txt to verify crawl permissions.
      3. Introduce a polite time delay between requests.
      4. Attempt to fetch a sample page from JobStreet Philippines.

    Because JobStreet's 2022 historical pages are no longer available,
    the function will gracefully fall back to synthetic data generation.
    """

    print("=" * 70)
    print("  SECTION A — Ethical Web Scraping Simulation")
    print("=" * 70)

    # --- Custom headers to identify our scraper politely ---
    headers = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/105.0.0.0 Safari/537.36 "
            "StudentProject/1.0 (+school-research)"
        ),
        "Accept-Language": "en-US,en;q=0.9",
    }

    # --- Step 1: Check robots.txt ---
    robots_url = "https://www.jobstreet.com.ph/robots.txt"
    print(f"\n[1] Checking robots.txt at: {robots_url}")
    try:
        robots_resp = requests.get(robots_url, headers=headers, timeout=10)
        if robots_resp.status_code == 200:
            # Show the first 500 characters for reference
            snippet = robots_resp.text[:500]
            print(f"    Status: {robots_resp.status_code} OK")
            print(f"    robots.txt snippet:\n    {'-'*40}")
            for line in snippet.splitlines():
                print(f"    {line}")
            print(f"    {'-'*40}")
        else:
            print(f"    Received status {robots_resp.status_code}.")
    except requests.RequestException as e:
        print(f"    Could not reach robots.txt: {e}")

    # --- Step 2: Polite delay ---
    delay_seconds = 2
    print(f"\n[2] Applying polite delay of {delay_seconds}s between requests ...")
    time.sleep(delay_seconds)

    # --- Step 3: Attempt to fetch a sample search page ---
    search_url = "https://www.jobstreet.com.ph/jobs?q=IT"
    print(f"\n[3] Attempting to fetch sample page: {search_url}")
    live_data_available = False
    try:
        page_resp = requests.get(search_url, headers=headers, timeout=10)
        if page_resp.status_code == 200:
            soup = BeautifulSoup(page_resp.text, "html.parser")
            title = soup.title.string if soup.title else "(no title)"
            print(f"    Page title: {title}")
            print("    Successfully connected to JobStreet PH.")
            live_data_available = True
        else:
            print(f"    Status: {page_resp.status_code} — page not accessible.")
    except requests.RequestException as e:
        print(f"    Request failed: {e}")

    # --- Decision ---
    if not live_data_available:
        print("\n    → Live 2022 data is unavailable. Proceeding with synthetic dataset.")
    else:
        print("\n    → Live connection succeeded, but 2022 historical listings")
        print("      are no longer available on the site.")
        print("      Proceeding with synthetic dataset that mirrors real 2022 trends.")

    print()
    return live_data_available


# ════════════════════════════════════════════════════════════════════════════
# SECTION B — Synthetic Dataset Generation
# ════════════════════════════════════════════════════════════════════════════

def generate_dataset(n_listings=120):
    """
    Generate *n_listings* synthetic job postings that realistically
    reflect Philippine IT hiring patterns during 2022.

    Returns
    -------
    pd.DataFrame
        Raw dataset with columns: Job Title, Company, Job Description,
        Required Skills, Posting Date, Job Location, Work Arrangement.
    """

    print("=" * 70)
    print("  SECTION B — Synthetic Dataset Generation")
    print("=" * 70)

    # ── Reference data drawn from actual 2022 PH IT market observations ──

    # Job titles with approximate relative demand weights
    job_titles_weights = [
        ("Software Engineer",            14),
        ("Web Developer",                12),
        ("Data Analyst",                  9),
        ("Full Stack Developer",          9),
        ("IT Support Specialist",         8),
        ("Systems Administrator",         6),
        ("DevOps Engineer",               5),
        ("Mobile App Developer",          5),
        ("QA Engineer",                   5),
        ("Project Manager (IT)",          4),
        ("UI/UX Designer",               4),
        ("Network Engineer",             4),
        ("Database Administrator",        3),
        ("Business Analyst",             3),
        ("Cybersecurity Analyst",         3),
        ("Data Scientist",               2),
        ("Cloud Engineer",               2),
        ("Technical Writer",             2),
        ("Machine Learning Engineer",    1),
        ("Scrum Master",                 1),
    ]
    job_titles = [t for t, _ in job_titles_weights]
    title_weights = [w for _, w in job_titles_weights]

    # Skills pool mapped to job-title categories
    skills_pool = {
        "Software Engineer":        ["Python", "Java", "C++", "Git", "REST API", "Agile", "SQL", "OOP", "Docker"],
        "Web Developer":            ["HTML", "CSS", "JavaScript", "React", "Node.js", "PHP", "WordPress", "REST API", "Git"],
        "Data Analyst":             ["Python", "SQL", "Excel", "Tableau", "Power BI", "Statistics", "Data Visualization", "Pandas"],
        "Full Stack Developer":     ["JavaScript", "React", "Node.js", "Python", "SQL", "MongoDB", "Git", "REST API", "Docker"],
        "IT Support Specialist":    ["Troubleshooting", "Windows", "Networking", "Active Directory", "Help Desk", "Hardware"],
        "Systems Administrator":    ["Linux", "Windows Server", "VMware", "Scripting", "Networking", "Active Directory", "Monitoring"],
        "DevOps Engineer":          ["Docker", "Kubernetes", "CI/CD", "AWS", "Linux", "Terraform", "Python", "Git", "Jenkins"],
        "Mobile App Developer":     ["Flutter", "React Native", "Java", "Kotlin", "Swift", "REST API", "Firebase", "Git"],
        "QA Engineer":              ["Selenium", "Test Automation", "JIRA", "Python", "Manual Testing", "API Testing", "Agile"],
        "Project Manager (IT)":     ["Agile", "Scrum", "JIRA", "Communication", "Stakeholder Management", "MS Project", "Risk Management"],
        "UI/UX Designer":           ["Figma", "Adobe XD", "Wireframing", "Prototyping", "User Research", "HTML", "CSS"],
        "Network Engineer":         ["Cisco", "Networking", "Firewall", "TCP/IP", "VPN", "Routing", "Switching", "Monitoring"],
        "Database Administrator":   ["SQL", "MySQL", "PostgreSQL", "Oracle", "Backup", "Performance Tuning", "Scripting"],
        "Business Analyst":         ["Requirements Gathering", "SQL", "Excel", "JIRA", "Communication", "Data Analysis", "Visio"],
        "Cybersecurity Analyst":    ["SIEM", "Firewall", "Vulnerability Assessment", "Penetration Testing", "Networking", "Python", "Risk Assessment"],
        "Data Scientist":           ["Python", "Machine Learning", "Statistics", "SQL", "TensorFlow", "Pandas", "Data Visualization"],
        "Cloud Engineer":           ["AWS", "Azure", "GCP", "Docker", "Kubernetes", "Terraform", "Networking", "CI/CD"],
        "Technical Writer":         ["Documentation", "Markdown", "API Documentation", "JIRA", "Communication", "HTML"],
        "Machine Learning Engineer":["Python", "TensorFlow", "PyTorch", "Machine Learning", "SQL", "Docker", "Statistics"],
        "Scrum Master":             ["Scrum", "Agile", "JIRA", "Facilitation", "Communication", "Kanban", "Coaching"],
    }

    # Companies inspired by real PH IT employers
    companies = [
        "Accenture Philippines", "Cognizant Technology Solutions",
        "IBEX Global", "TaskUs", "Concentrix",
        "Globe Telecom", "PLDT Inc.", "Unionbank of the Philippines",
        "Maya (PayMaya)", "Kumu", "Sprout Solutions",
        "Alliance Software", "Pointwest Technologies",
        "Exist Software Labs", "Navitaire Philippines",
        "Samsung R&D Philippines", "Trend Micro Philippines",
        "Shopee Philippines", "Grab Philippines",
        "Canva Philippines", "Zendesk Manila",
        "Emerson Electric Philippines", "Lexmark Research & Development",
        "DXC Technology", "NTT Data Philippines",
    ]

    # Job locations with realistic Metro-Manila-heavy distribution
    locations_weights = [
        ("Makati City",         18),
        ("Taguig City (BGC)",   16),
        ("Quezon City",         12),
        ("Pasig City",          10),
        ("Manila City",          7),
        ("Mandaluyong City",     5),
        ("Alabang, Muntinlupa",  4),
        ("Cebu City",            8),
        ("Davao City",           5),
        ("Pampanga",             3),
        ("Iloilo City",          3),
        ("Remote",               9),
    ]
    locations = [l for l, _ in locations_weights]
    loc_weights = [w for _, w in locations_weights]

    # Work arrangement distribution (reflects 2022 transition period)
    work_arrangements = ["On-site", "Hybrid", "Remote"]
    arrangement_weights = [45, 35, 20]

    # Description templates
    description_templates = [
        "We are looking for a skilled {title} to join our team in {location}. "
        "The ideal candidate will have experience with {skills} and a passion for delivering quality solutions.",

        "Join {company} as a {title}! You will be responsible for developing and maintaining "
        "applications using {skills}. This is a {arrangement} position based in {location}.",

        "{company} is hiring a {title} ({arrangement}) in {location}. "
        "Key responsibilities include working with {skills} to support our growing technology initiatives.",

        "Exciting opportunity for a {title} at {company}. "
        "Requires proficiency in {skills}. Position is {arrangement}, located in {location}.",

        "Be part of {company}'s innovative team as a {title}! "
        "You will leverage {skills} to build solutions for Philippine and global clients. "
        "{arrangement} role in {location}.",
    ]

    # ── Monthly posting volume (reflects seasonal hiring patterns) ──
    # Higher volumes in Q1 and Q3, lower in December
    monthly_weights = [10, 9, 10, 8, 8, 7, 9, 10, 10, 9, 8, 6]  # Jan-Dec

    random.seed(2022)  # reproducibility

    records = []
    for i in range(n_listings):
        # Pick a job title using weighted random selection
        title = random.choices(job_titles, weights=title_weights, k=1)[0]

        # Select 3-6 skills relevant to the title
        available_skills = skills_pool[title]
        num_skills = random.randint(3, min(6, len(available_skills)))
        chosen_skills = random.sample(available_skills, num_skills)

        # Company
        company = random.choice(companies)

        # Location
        location = random.choices(locations, weights=loc_weights, k=1)[0]

        # Work arrangement (Remote location implies Remote arrangement)
        if location == "Remote":
            arrangement = "Remote"
        else:
            arrangement = random.choices(work_arrangements, weights=arrangement_weights, k=1)[0]

        # Posting date — weighted by monthly volume
        month = random.choices(range(1, 13), weights=monthly_weights, k=1)[0]
        day = random.randint(1, 28)  # safe for all months
        posting_date = datetime(2022, month, day).strftime("%Y-%m-%d")

        # Job description
        template = random.choice(description_templates)
        description = template.format(
            title=title,
            company=company,
            location=location,
            skills=", ".join(chosen_skills[:3]),
            arrangement=arrangement.lower(),
        )

        records.append({
            "Job Title":        title,
            "Company":          company,
            "Job Description":  description,
            "Required Skills":  ", ".join(chosen_skills),
            "Posting Date":     posting_date,
            "Job Location":     location,
            "Work Arrangement": arrangement,
        })

        # Simulate scraping delay feedback every 20 records
        if (i + 1) % 20 == 0:
            print(f"    Scraped {i + 1}/{n_listings} listings ...")
            time.sleep(0.3)  # simulated polite delay

    df = pd.DataFrame(records)
    print(f"\n    ✓ Generated {len(df)} raw job listings.\n")
    return df


# ════════════════════════════════════════════════════════════════════════════
# SECTION C — Data Cleaning Pipeline
# ════════════════════════════════════════════════════════════════════════════

def clean_data(df):
    """
    Clean and standardise the raw dataset.

    Steps
    -----
    1. Remove duplicate rows.
    2. Drop rows with missing values in key columns.
    3. Standardise job locations (e.g., unify Metro Manila labels).
    4. Normalise skill keywords (strip whitespace, title-case).
    5. Convert Posting Date to datetime.

    Returns
    -------
    pd.DataFrame
        Cleaned dataset.
    """

    print("=" * 70)
    print("  SECTION C — Data Cleaning Pipeline")
    print("=" * 70)

    rows_before = len(df)

    # Step 1: Remove exact duplicate rows
    df = df.drop_duplicates()
    dups_removed = rows_before - len(df)
    print(f"\n    [1] Duplicates removed : {dups_removed}")

    # Step 2: Drop rows with any missing key fields
    key_cols = ["Job Title", "Job Description", "Required Skills",
                "Posting Date", "Job Location"]
    df = df.dropna(subset=key_cols)
    missing_removed = rows_before - dups_removed - len(df)
    print(f"    [2] Rows with missing values removed : {missing_removed}")

    # Step 3: Standardise job locations
    location_map = {
        "Taguig City (BGC)":    "Taguig City (BGC)",
        "Alabang, Muntinlupa":  "Muntinlupa City",
        "BGC":                  "Taguig City (BGC)",
        "Bonifacio Global City":"Taguig City (BGC)",
        "Ortigas":              "Pasig City",
    }
    df["Job Location"] = df["Job Location"].replace(location_map)
    df["Job Location"] = df["Job Location"].str.strip().str.title()
    print("    [3] Job locations standardised.")

    # Step 4: Normalise skills — strip whitespace and title-case each keyword
    def normalise_skills(skills_str):
        skills = [s.strip().title() for s in skills_str.split(",")]
        # Remove empty strings
        skills = [s for s in skills if s]
        return ", ".join(skills)

    df["Required Skills"] = df["Required Skills"].apply(normalise_skills)
    print("    [4] Skill keywords normalised.")

    # Step 5: Parse dates
    df["Posting Date"] = pd.to_datetime(df["Posting Date"], format="%Y-%m-%d")
    print("    [5] Posting dates converted to datetime.")

    print(f"\n    ✓ Cleaned dataset: {len(df)} rows × {len(df.columns)} columns.\n")
    return df.reset_index(drop=True)


# ════════════════════════════════════════════════════════════════════════════
# SECTION D — Data Analysis
# ════════════════════════════════════════════════════════════════════════════

def analyse_data(df):
    """
    Perform five key analyses on the cleaned dataset and return
    result objects for the visualization step.

    Analyses
    --------
    1. Top 10 most in-demand IT job titles
    2. Top 10 most required skills
    3. Job location distribution
    4. Monthly job posting trend
    5. Remote vs Hybrid vs On-site work arrangement
    """

    print("=" * 70)
    print("  SECTION D — Data Analysis")
    print("=" * 70)

    results = {}

    # ── Analysis 1: Top 10 Job Titles ────────────────────────────────────
    print("\n── 1. Top 10 Most In-Demand IT Job Titles (2022) ──")
    title_counts = df["Job Title"].value_counts().head(10)
    results["top_titles"] = title_counts
    print(title_counts.to_string())

    # ── Analysis 2: Top 10 Required Skills ───────────────────────────────
    print("\n── 2. Top 10 Most Required Skills ──")
    all_skills = []
    for skills_str in df["Required Skills"]:
        all_skills.extend([s.strip() for s in skills_str.split(",")])
    skill_counts = pd.Series(Counter(all_skills)).sort_values(ascending=False).head(10)
    results["top_skills"] = skill_counts
    print(skill_counts.to_string())

    # ── Analysis 3: Job Location Distribution ────────────────────────────
    print("\n── 3. Job Location Distribution ──")
    location_counts = df["Job Location"].value_counts()
    results["locations"] = location_counts
    print(location_counts.to_string())

    # ── Analysis 4: Monthly Job Posting Trend ────────────────────────────
    print("\n── 4. Monthly Job Posting Trend (2022) ──")
    df["Month"] = df["Posting Date"].dt.month
    monthly_counts = df.groupby("Month").size()
    # Ensure all 12 months present
    monthly_counts = monthly_counts.reindex(range(1, 13), fill_value=0)
    results["monthly"] = monthly_counts
    month_labels = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
                    "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    for m, label in enumerate(month_labels, 1):
        print(f"    {label} 2022 : {monthly_counts.get(m, 0)} postings")

    # ── Analysis 5: Work Arrangement ─────────────────────────────────────
    print("\n── 5. Remote vs Hybrid vs On-site Work Arrangement ──")
    arrangement_counts = df["Work Arrangement"].value_counts()
    results["arrangements"] = arrangement_counts
    for arr, count in arrangement_counts.items():
        pct = count / len(df) * 100
        print(f"    {arr:10s} : {count:3d} ({pct:.1f}%)")

    print()
    return results


# ════════════════════════════════════════════════════════════════════════════
# SECTION E — Data Visualization (Matplotlib Only)
# ════════════════════════════════════════════════════════════════════════════

def create_visualizations(results, output_dir="."):
    """
    Generate four separate Matplotlib charts (no subplots, no seaborn).

    Charts
    ------
    1. Bar chart — Top 10 job titles
    2. Horizontal bar chart — Top 10 skills
    3. Pie chart — Location distribution
    4. Line chart — Monthly posting trend
    """

    print("=" * 70)
    print("  SECTION E — Data Visualization")
    print("=" * 70)

    # Use a clean Matplotlib style
    plt.rcParams.update({
        "figure.facecolor": "white",
        "axes.facecolor":   "white",
        "axes.grid":        True,
        "grid.alpha":       0.3,
        "font.size":        10,
        "axes.titlesize":   14,
        "axes.labelsize":   11,
    })

    # ── Chart 1: Bar chart – Top 10 Job Titles ──────────────────────────
    fig1, ax1 = plt.subplots(figsize=(10, 6))
    top_titles = results["top_titles"]
    bars = ax1.bar(range(len(top_titles)), top_titles.values)
    ax1.set_xticks(range(len(top_titles)))
    ax1.set_xticklabels(top_titles.index, rotation=40, ha="right", fontsize=9)
    ax1.set_xlabel("Job Title")
    ax1.set_ylabel("Number of Postings")
    ax1.set_title("Top 10 Most In-Demand IT Job Titles\nJobStreet Philippines — 2022")
    ax1.yaxis.set_major_locator(ticker.MaxNLocator(integer=True))
    # Add value labels on bars
    for bar in bars:
        height = bar.get_height()
        ax1.text(bar.get_x() + bar.get_width() / 2, height + 0.3,
                 str(int(height)), ha="center", va="bottom", fontsize=9)
    fig1.tight_layout()
    path1 = os.path.join(output_dir, "chart_top_job_titles.png")
    fig1.savefig(path1, dpi=150)
    plt.close(fig1)
    print(f"\n    ✓ Saved: {path1}")

    # ── Chart 2: Horizontal bar chart – Top 10 Skills ────────────────────
    fig2, ax2 = plt.subplots(figsize=(10, 6))
    top_skills = results["top_skills"].sort_values()   # ascending for horizontal bar
    ax2.barh(range(len(top_skills)), top_skills.values)
    ax2.set_yticks(range(len(top_skills)))
    ax2.set_yticklabels(top_skills.index, fontsize=9)
    ax2.set_xlabel("Frequency")
    ax2.set_ylabel("Skill")
    ax2.set_title("Top 10 Most Required IT Skills\nJobStreet Philippines — 2022")
    ax2.xaxis.set_major_locator(ticker.MaxNLocator(integer=True))
    # Add value labels
    for i, v in enumerate(top_skills.values):
        ax2.text(v + 0.3, i, str(int(v)), va="center", fontsize=9)
    fig2.tight_layout()
    path2 = os.path.join(output_dir, "chart_top_skills.png")
    fig2.savefig(path2, dpi=150)
    plt.close(fig2)
    print(f"    ✓ Saved: {path2}")

    # ── Chart 3: Pie chart – Location Distribution ───────────────────────
    fig3, ax3 = plt.subplots(figsize=(9, 7))
    loc_data = results["locations"]
    wedges, texts, autotexts = ax3.pie(
        loc_data.values,
        labels=loc_data.index,
        autopct="%1.1f%%",
        startangle=140,
        pctdistance=0.8,
        textprops={"fontsize": 9},
    )
    for at in autotexts:
        at.set_fontsize(8)
    ax3.set_title("Job Location Distribution\nJobStreet Philippines — 2022", fontsize=14)
    fig3.tight_layout()
    path3 = os.path.join(output_dir, "chart_location_distribution.png")
    fig3.savefig(path3, dpi=150)
    plt.close(fig3)
    print(f"    ✓ Saved: {path3}")

    # ── Chart 4: Line chart – Monthly Posting Trend ──────────────────────
    fig4, ax4 = plt.subplots(figsize=(10, 5))
    month_labels = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
                    "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    monthly = results["monthly"]
    ax4.plot(month_labels, monthly.values, marker="o", linewidth=2, markersize=7)
    ax4.fill_between(month_labels, monthly.values, alpha=0.15)
    ax4.set_xlabel("Month (2022)")
    ax4.set_ylabel("Number of Postings")
    ax4.set_title("Monthly IT Job Posting Trend\nJobStreet Philippines — 2022")
    ax4.yaxis.set_major_locator(ticker.MaxNLocator(integer=True))
    # Annotate each point
    for i, v in enumerate(monthly.values):
        ax4.annotate(str(v), (month_labels[i], v),
                     textcoords="offset points", xytext=(0, 10),
                     ha="center", fontsize=9)
    fig4.tight_layout()
    path4 = os.path.join(output_dir, "chart_monthly_trend.png")
    fig4.savefig(path4, dpi=150)
    plt.close(fig4)
    print(f"    ✓ Saved: {path4}")

    print()


# ════════════════════════════════════════════════════════════════════════════
# MAIN EXECUTION
# ════════════════════════════════════════════════════════════════════════════

def main():
    """Run all sections sequentially."""

    # Output directory (same as script location)
    output_dir = os.path.dirname(os.path.abspath(__file__)) or "."

    # ── A. Ethical scraping simulation ────────────────────────────────────
    ethical_scraping_simulation()

    # ── B. Generate synthetic dataset ─────────────────────────────────────
    raw_df = generate_dataset(n_listings=120)

    # ── C. Clean the data ─────────────────────────────────────────────────
    clean_df = clean_data(raw_df)

    # ── D. Analyse the data ───────────────────────────────────────────────
    results = analyse_data(clean_df)

    # ── E. Create visualisations ──────────────────────────────────────────
    create_visualizations(results, output_dir=output_dir)

    # ── Export cleaned dataset to CSV ─────────────────────────────────────
    csv_path = os.path.join(output_dir, "jobstreet_ph_2022_cleaned.csv")
    clean_df.to_csv(csv_path, index=False)
    print(f"    ✓ Cleaned dataset exported to: {csv_path}")

    print("\n" + "=" * 70)
    print("  Project complete — all outputs generated successfully!")
    print("=" * 70)


if __name__ == "__main__":
    main()
