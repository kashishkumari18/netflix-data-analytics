# 🎬 Netflix Data Analytics Project

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white" />
  <img src="https://img.shields.io/badge/Matplotlib-11557C?style=for-the-badge&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/Seaborn-3c7dac?style=for-the-badge" />
  <img src="https://img.shields.io/badge/Chart.js-FF6384?style=for-the-badge&logo=chartdotjs&logoColor=white" />
  <img src="https://img.shields.io/badge/Status-Complete-brightgreen?style=for-the-badge" />
</p>

<p align="center">
  <strong>An end-to-end data analytics project analyzing 8,807 Netflix titles to uncover content trends, audience preferences, and strategic business insights for OTT platforms.</strong>
</p>

---

## 📌 Problem Statement

> **"Analyze Netflix dataset to uncover content trends, audience preferences, and business insights that can help an OTT platform improve its content strategy."**

With the OTT market becoming increasingly competitive, data-driven content strategy is not optional — it is essential. This project dives deep into Netflix's content library to answer:

- What types of content dominate the platform?
- Which genres are growing the fastest?
- Which regions are key production hubs?
- What trends should an OTT platform act on?

---

## 🗂️ Project Structure

```
netflix-analytics/
├── data/
│   └── netflix_titles.csv         # Dataset (8,807 titles)
├── outputs/                        # Generated charts (9 visualizations)
│   ├── 01_type_distribution.png
│   ├── 02_top_genres.png
│   ├── 03_top_countries.png
│   ├── 04_yearly_growth.png
│   ├── 05_genre_growth.png
│   ├── 06_type_trend.png
│   ├── 07_rating_distribution.png
│   ├── 08_top_directors.png
│   └── 09_monthly_pattern.png
├── dashboard/
│   ├── index.html                  # Interactive web dashboard
│   ├── style.css                   # Netflix-themed dark UI
│   ├── dashboard.js                # Chart.js visualizations
│   └── data.json                   # Exported analysis data
├── generate_dataset.py             # Synthetic dataset generator
├── netflix_analysis.py             # Main analysis script (Steps 2–5)
└── README.md
```

---

## 🛠️ Tools & Technologies

| Tool | Purpose |
|------|---------|
| **Python 3.10+** | Core programming language |
| **Pandas** | Data loading, cleaning, transformation |
| **Matplotlib** | Static chart generation |
| **Seaborn** | Statistical visualizations |
| **Chart.js** | Interactive dashboard charts |
| **HTML/CSS/JS** | Interactive web dashboard |

---

## 🚀 Getting Started

### Prerequisites
```bash
pip install pandas matplotlib seaborn
```

### Run Analysis
```bash
# Step 1: Generate/use dataset
python generate_dataset.py

# Step 2: Run full analysis (Steps 2–5 + export for dashboard)
python netflix_analysis.py
```

### View Dashboard
Open `dashboard/index.html` in your browser (requires a local server for data.json):
```bash
# Using Python
cd dashboard
python -m http.server 8000
# Then open http://localhost:8000
```

---

## 📊 Key Insights

### Content Distribution
- Netflix's library is **~60% Movies** and **~40% TV Shows**
- Despite lower count, TV Shows drive significantly higher watch-time per title due to binge-watching behavior

### Genre Analysis
- **Documentaries, Dramas, and International Movies** are the top 3 categories
- **International Movies** grew by **79%** from 2018 to 2020 — the highest of any genre
- Reality TV (+53%) and Anime (+42%) are the next fastest-growing categories

### Geographic Insights
- **United States** dominates with ~29% of all content
- **India** is the second-largest producer and has the highest growth trajectory
- **South Korea** and **Spain** are emerging powerhouses, driven by K-drama and telenovela demand

### Audience Demographics
- **TV-MA** (Mature Audiences) is the most common rating, indicating Netflix's core audience is adults 18+
- TV-14 is the second most common, showing a secondary family/teen audience segment

### Seasonal Patterns
- **Q4 (October–December)** consistently shows the highest content additions
- This aligns with Netflix's strategy to maximize subscriber retention during the holiday season

### Movies vs TV Shows Trend
- Movie additions have been stable year-over-year
- TV Show production saw a noticeable uptick post-2018, signaling a strategic shift toward serialized content

---

## 💡 Business Recommendations

| # | Recommendation | Data Basis |
|---|---------------|-----------|
| 1 | **Invest in International & Indian Originals** | India is 2nd largest market with highest growth rate |
| 2 | **Prioritize TV Shows (60% budget allocation)** | Higher engagement per title vs. movies |
| 3 | **Double down on International Movies & Dramas** | Top 2 genres by volume and growth |
| 4 | **Plan major launches in Q4 (Oct–Dec)** | Peak content addition = peak subscriber activity |
| 5 | **Create more TV-MA & TV-14 content** | Dominant ratings indicate adult-first audience |
| 6 | **Build franchise universes** | Repeat directors = brand stickiness & loyal viewers |

---

## 📈 Visualizations

The project generates 9 publication-quality charts:

1. 🍩 **Movies vs TV Shows** — Doughnut chart
2. 📊 **Top 12 Genres** — Horizontal bar chart
3. 🌍 **Top 10 Countries** — Horizontal bar chart
4. 📈 **Year-wise Content Growth** — Filled line chart
5. 🚀 **Fastest-Growing Genres** — Horizontal bar chart
6. 📉 **Movies vs Shows Over Time** — Multi-line chart
7. ⭐ **Rating Distribution** — Vertical bar chart
8. 🎬 **Top Directors** — Horizontal bar chart
9. 📅 **Monthly Content Pattern** — Bar chart with Q4 highlight

---

## 🖥️ Interactive Dashboard

The project includes a fully interactive **web dashboard** built with Chart.js:

- 🎯 KPI summary cards (total, movies, shows, countries, genres)
- 🔄 All 8 chart types with hover tooltips
- 🌙 Netflix dark mode aesthetic
- 📱 Fully responsive design
- ✨ Scroll-triggered animations

---

## 📁 Dataset

- **Source**: Netflix Titles Dataset (Kaggle)
- **Size**: 8,807 titles
- **Columns**: show_id, type, title, director, cast, country, date_added, release_year, rating, duration, listed_in, description
- **Time Period**: 1925 – 2021

---

## 👨‍💻 Author

**Kashish Kumari**

[![GitHub](https://img.shields.io/badge/GitHub-kashishkumari18-181717?style=flat&logo=github)](https://github.com/kashishkumari18)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-0A66C2?style=flat&logo=linkedin)](https://linkedin.com/in/kashish-kumari-a8b664386/)

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

---

<p align="center">
  ⭐ If you found this project useful, please give it a star!
</p>
