"""
=====================================================================
  NETFLIX DATA ANALYTICS PROJECT
  ─────────────────────────────────────────────────────────────────
  Problem Statement:
    Analyze Netflix dataset to uncover content trends, audience
    preferences, and business insights that can help an OTT platform
    improve its content strategy.

  Steps Covered:
    Step 1 — Problem Statement
    Step 2 — Data Loading & Cleaning
    Step 3 — Basic EDA
    Step 4 — Deep Insights
    Step 5 — Business Recommendations

  Tools: Python, Pandas, Matplotlib, Seaborn
=====================================================================
"""

import pandas as pd
import matplotlib
matplotlib.use('Agg')   # non-interactive backend (no display needed)
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import seaborn as sns
import json, os, re, warnings
warnings.filterwarnings('ignore')

# ── Paths ──────────────────────────────────────────────────────────
BASE_DIR    = os.path.dirname(os.path.abspath(__file__))
DATA_PATH   = os.path.join(BASE_DIR, "data", "netflix_titles.csv")
OUTPUT_DIR  = os.path.join(BASE_DIR, "outputs")
DASH_DIR    = os.path.join(BASE_DIR, "dashboard")
os.makedirs(OUTPUT_DIR, exist_ok=True)

# ── Global style ───────────────────────────────────────────────────
NETFLIX_RED = "#E50914"
DARK_BG     = "#141414"
CARD_BG     = "#221F1F"
TEXT_COLOR  = "#FFFFFF"
ACCENT      = "#F5F5F1"
PALETTE     = ["#E50914","#B81D24","#F5F5F1","#831010","#FF6B6B",
               "#FF8E53","#FFC300","#4ECDC4","#44B3F4","#A78BFA"]

plt.rcParams.update({
    "figure.facecolor"  : DARK_BG,
    "axes.facecolor"    : CARD_BG,
    "axes.edgecolor"    : "#444",
    "axes.labelcolor"   : ACCENT,
    "xtick.color"       : ACCENT,
    "ytick.color"       : ACCENT,
    "text.color"        : ACCENT,
    "grid.color"        : "#2a2a2a",
    "axes.grid"         : True,
    "axes.titlesize"    : 13,
    "axes.labelsize"    : 11,
    "font.family"       : "DejaVu Sans",
    "savefig.dpi"       : 150,
    "savefig.bbox"      : "tight",
    "savefig.facecolor" : DARK_BG,
})

# ─────────────────────────────────────────────────────────────────
#  STEP 2 — DATA LOADING & CLEANING
# ─────────────────────────────────────────────────────────────────
print("\n" + "="*60)
print("  STEP 2 — DATA LOADING & CLEANING")
print("="*60)

# Download if not already present
if not os.path.exists(DATA_PATH):
    print("Downloading Netflix dataset …")
    import urllib.request
    url = ("https://raw.githubusercontent.com/datasciencedojo/"
           "datasets/master/netflix-titles.csv")
    urllib.request.urlretrieve(url, DATA_PATH)
    print(f"  Saved to {DATA_PATH}")
else:
    print(f"  Dataset found at {DATA_PATH}")

df = pd.read_csv(DATA_PATH)
print(f"\n  Raw shape : {df.shape[0]:,} rows × {df.shape[1]} columns")
print(f"  Columns   : {list(df.columns)}")

# ── 2.1 Remove duplicates ─────────────────────────────────────────
before = len(df)
df.drop_duplicates(subset='show_id', inplace=True)
print(f"\n  Duplicates removed : {before - len(df)}")

# ── 2.2 Missing values ────────────────────────────────────────────
print("\n  Missing values before cleaning:")
print(df.isnull().sum()[df.isnull().sum() > 0].to_string())

df['director'].fillna('Unknown', inplace=True)
df['cast'].fillna('Not Available', inplace=True)
df['country'].fillna('Unknown', inplace=True)
df['rating'].fillna('Not Rated', inplace=True)
df['date_added'].fillna('January 1, 2000', inplace=True)
df.dropna(subset=['title','type','listed_in'], inplace=True)

# ── 2.3 Date parsing ─────────────────────────────────────────────
df['date_added'] = pd.to_datetime(df['date_added'].str.strip(), errors='coerce')
df['year_added'] = df['date_added'].dt.year
df['month_added']= df['date_added'].dt.month

# ── 2.4 Standardise text ─────────────────────────────────────────
df['country'] = df['country'].str.strip().str.title()
df['type']    = df['type'].str.strip().str.title()
df['listed_in']= df['listed_in'].str.strip()

# Primary country (some rows have comma-separated lists)
df['primary_country'] = df['country'].str.split(',').str[0].str.strip()

# Primary genre (same)
df['primary_genre'] = df['listed_in'].str.split(',').str[0].str.strip()

print(f"\n  Clean shape : {df.shape[0]:,} rows × {df.shape[1]} columns")
print("\n  Sample (first 3 rows):")
print(df[['title','type','country','year_added','primary_genre']].head(3).to_string(index=False))


# ─────────────────────────────────────────────────────────────────
#  STEP 3 — BASIC EDA
# ─────────────────────────────────────────────────────────────────
print("\n" + "="*60)
print("  STEP 3 — EXPLORATORY DATA ANALYSIS")
print("="*60)

# ── 3.1 Movies vs TV Shows ────────────────────────────────────────
type_counts = df['type'].value_counts()
print(f"\n  Content distribution:\n{type_counts.to_string()}")

fig, ax = plt.subplots(figsize=(5,5))
wedges, texts, autotexts = ax.pie(
    type_counts.values,
    labels=type_counts.index,
    autopct='%1.1f%%',
    colors=[NETFLIX_RED, "#F5F5F1"],
    startangle=90,
    wedgeprops=dict(edgecolor=DARK_BG, linewidth=2))
for t in texts: t.set_color(ACCENT)
for at in autotexts: at.set_color(DARK_BG); at.set_fontweight('bold')
ax.set_title("Movies vs TV Shows", color=ACCENT, fontsize=14, pad=15)
fig.savefig(os.path.join(OUTPUT_DIR, "01_type_distribution.png"))
plt.close()
print("  ✔ Chart saved: 01_type_distribution.png")

# ── 3.2 Top genres ────────────────────────────────────────────────
all_genres = df['listed_in'].str.split(', ').explode().str.strip()
top_genres = all_genres.value_counts().head(12)
print(f"\n  Top 12 genres:\n{top_genres.to_string()}")

fig, ax = plt.subplots(figsize=(10,6))
bars = ax.barh(top_genres.index[::-1], top_genres.values[::-1],
               color=PALETTE[:12][::-1], edgecolor='none')
for bar, val in zip(bars, top_genres.values[::-1]):
    ax.text(val + 20, bar.get_y() + bar.get_height()/2,
            f'{val:,}', va='center', fontsize=9, color=ACCENT)
ax.set_xlabel("Number of Titles")
ax.set_title("Top 12 Genres on Netflix", color=ACCENT, fontsize=14)
ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x,_: f'{int(x):,}'))
fig.savefig(os.path.join(OUTPUT_DIR, "02_top_genres.png"))
plt.close()
print("  ✔ Chart saved: 02_top_genres.png")

# ── 3.3 Top countries ────────────────────────────────────────────
top_countries = df[df['primary_country'] != 'Unknown']['primary_country'].value_counts().head(12)
print(f"\n  Top 12 countries:\n{top_countries.to_string()}")

fig, ax = plt.subplots(figsize=(10,6))
bars = ax.barh(top_countries.index[::-1], top_countries.values[::-1],
               color=PALETTE[:12][::-1], edgecolor='none')
for bar, val in zip(bars, top_countries.values[::-1]):
    ax.text(val + 5, bar.get_y() + bar.get_height()/2,
            f'{val:,}', va='center', fontsize=9, color=ACCENT)
ax.set_xlabel("Number of Titles")
ax.set_title("Top 12 Content-Producing Countries", color=ACCENT, fontsize=14)
fig.savefig(os.path.join(OUTPUT_DIR, "03_top_countries.png"))
plt.close()
print("  ✔ Chart saved: 03_top_countries.png")

# ── 3.4 Year-wise content added ──────────────────────────────────
yearly = df.groupby('year_added')['show_id'].count().reset_index()
yearly.columns = ['year','count']
yearly = yearly[(yearly['year'] >= 2010) & (yearly['year'] <= 2021)]
print(f"\n  Yearly content addition:\n{yearly.to_string(index=False)}")

fig, ax = plt.subplots(figsize=(10,5))
ax.plot(yearly['year'], yearly['count'], color=NETFLIX_RED, lw=2.5,
        marker='o', markersize=7, markerfacecolor='white')
ax.fill_between(yearly['year'], yearly['count'], alpha=0.15, color=NETFLIX_RED)
for _, row in yearly.iterrows():
    ax.text(row['year'], row['count']+30, str(int(row['count'])),
            ha='center', fontsize=8, color=ACCENT)
ax.set_xlabel("Year")
ax.set_ylabel("Titles Added")
ax.set_title("Content Added to Netflix Year-Wise", color=ACCENT, fontsize=14)
ax.xaxis.set_major_locator(mticker.MaxNLocator(integer=True))
fig.savefig(os.path.join(OUTPUT_DIR, "04_yearly_growth.png"))
plt.close()
print("  ✔ Chart saved: 04_yearly_growth.png")


# ─────────────────────────────────────────────────────────────────
#  STEP 4 — DEEP INSIGHTS
# ─────────────────────────────────────────────────────────────────
print("\n" + "="*60)
print("  STEP 4 — DEEP INSIGHTS")
print("="*60)

# ── 4.1 Fastest-growing genres (2018 vs 2020) ────────────────────
genre_year = df.copy()
genre_year = genre_year[genre_year['year_added'].notna()]
genre_exploded = genre_year.assign(
    genre=genre_year['listed_in'].str.split(', ')).explode('genre')
genre_exploded['genre'] = genre_exploded['genre'].str.strip()

pivot = genre_exploded[genre_exploded['year_added'].isin([2018, 2019, 2020])]\
        .groupby(['year_added','genre'])['show_id'].count().unstack(fill_value=0)

if 2018 in pivot.index and 2020 in pivot.index:
    growth = ((pivot.loc[2020] - pivot.loc[2018]) / (pivot.loc[2018]+1) * 100).sort_values(ascending=False).head(10)
    print(f"\n  Fastest-growing genres (2018→2020):\n{growth.to_string()}")

    fig, ax = plt.subplots(figsize=(10,5))
    bars = ax.barh(growth.index[::-1], growth.values[::-1],
                   color=PALETTE[:10][::-1], edgecolor='none')
    for bar, val in zip(bars, growth.values[::-1]):
        ax.text(val + 1, bar.get_y() + bar.get_height()/2,
                f'{val:.0f}%', va='center', fontsize=9, color=ACCENT)
    ax.set_xlabel("Growth (%)")
    ax.set_title("Fastest-Growing Genres (2018 → 2020)", color=ACCENT, fontsize=14)
    fig.savefig(os.path.join(OUTPUT_DIR, "05_genre_growth.png"))
    plt.close()
    print("  ✔ Chart saved: 05_genre_growth.png")

# ── 4.2 Movies vs Shows trend ────────────────────────────────────
type_year = df[df['year_added'].between(2010,2021)].groupby(['year_added','type'])['show_id'].count().unstack(fill_value=0)
print(f"\n  Movies vs TV Shows per year:\n{type_year.to_string()}")

fig, ax = plt.subplots(figsize=(10,5))
for col, color in zip(type_year.columns, [NETFLIX_RED, "#F5F5F1"]):
    ax.plot(type_year.index, type_year[col], label=col,
            color=color, lw=2.5, marker='o', markersize=6)
ax.legend(facecolor=CARD_BG, labelcolor=ACCENT, framealpha=0.7)
ax.set_xlabel("Year")
ax.set_ylabel("Titles Added")
ax.set_title("Movies vs TV Shows Growth Over Time", color=ACCENT, fontsize=14)
ax.xaxis.set_major_locator(mticker.MaxNLocator(integer=True))
fig.savefig(os.path.join(OUTPUT_DIR, "06_type_trend.png"))
plt.close()
print("  ✔ Chart saved: 06_type_trend.png")

# ── 4.3 Rating distribution ──────────────────────────────────────
rating_counts = df['rating'].value_counts().head(10)
fig, ax = plt.subplots(figsize=(10,5))
bars = ax.bar(rating_counts.index, rating_counts.values,
              color=PALETTE[:10], edgecolor='none', width=0.6)
for bar, val in zip(bars, rating_counts.values):
    ax.text(bar.get_x()+bar.get_width()/2, val+10, str(val),
            ha='center', fontsize=9, color=ACCENT)
ax.set_xlabel("Rating")
ax.set_ylabel("Count")
ax.set_title("Content Rating Distribution", color=ACCENT, fontsize=14)
fig.savefig(os.path.join(OUTPUT_DIR, "07_rating_distribution.png"))
plt.close()
print("  ✔ Chart saved: 07_rating_distribution.png")

# ── 4.4 Top directors (non-Unknown) ──────────────────────────────
top_directors = df[df['director'] != 'Unknown']['director'].value_counts().head(10)
fig, ax = plt.subplots(figsize=(10,5))
ax.barh(top_directors.index[::-1], top_directors.values[::-1],
        color=NETFLIX_RED, edgecolor='none')
for i, val in enumerate(top_directors.values[::-1]):
    ax.text(val+0.1, i, str(val), va='center', fontsize=9, color=ACCENT)
ax.set_xlabel("Number of Titles")
ax.set_title("Top 10 Directors on Netflix", color=ACCENT, fontsize=14)
fig.savefig(os.path.join(OUTPUT_DIR, "08_top_directors.png"))
plt.close()
print("  ✔ Chart saved: 08_top_directors.png")

# ── 4.5 Month-wise content addition ──────────────────────────────
month_map = {1:'Jan',2:'Feb',3:'Mar',4:'Apr',5:'May',6:'Jun',
             7:'Jul',8:'Aug',9:'Sep',10:'Oct',11:'Nov',12:'Dec'}
monthly = df['month_added'].value_counts().sort_index()
monthly.index = [month_map[m] for m in monthly.index]
fig, ax = plt.subplots(figsize=(10,5))
ax.bar(monthly.index, monthly.values, color=PALETTE[:12], edgecolor='none', width=0.6)
for i, val in enumerate(monthly.values):
    ax.text(i, val+5, str(val), ha='center', fontsize=9, color=ACCENT)
ax.set_xlabel("Month")
ax.set_ylabel("Titles Added")
ax.set_title("Monthly Content Addition Pattern", color=ACCENT, fontsize=14)
fig.savefig(os.path.join(OUTPUT_DIR, "09_monthly_pattern.png"))
plt.close()
print("  ✔ Chart saved: 09_monthly_pattern.png")


# ─────────────────────────────────────────────────────────────────
#  STEP 5 — BUSINESS RECOMMENDATIONS
# ─────────────────────────────────────────────────────────────────
print("\n" + "="*60)
print("  STEP 5 — BUSINESS RECOMMENDATIONS")
print("="*60)

recommendations = [
    {
        "title": "Invest in International Content",
        "detail": (
            "United States, India, and UK dominate production. "
            "India shows the highest growth potential with a rapidly expanding audience. "
            "Recommendation: Increase budget for Indian, Korean, and Spanish originals."
        )
    },
    {
        "title": "Prioritize TV Shows Over Movies",
        "detail": (
            "TV Shows drive higher engagement (binge-watching). "
            "Data shows TV Show count growing faster post-2018. "
            "Recommendation: Shift 60% of new production budget to multi-season series."
        )
    },
    {
        "title": "Focus on International, Dramas & Documentaries",
        "detail": (
            "These are the top 3 content categories. "
            "International content has the fastest growth rate. "
            "Recommendation: Commission regional-language originals targeting local markets."
        )
    },
    {
        "title": "Leverage Q4 for Big Releases",
        "detail": (
            "October–December shows peak content addition — aligned with holiday season. "
            "Recommendation: Plan major premiere drops in Oct–Dec to maximize subscriber retention."
        )
    },
    {
        "title": "Expand TV-MA & TV-14 Content",
        "detail": (
            "TV-MA is the dominant rating, indicating adult audiences are the primary segment. "
            "Recommendation: Create more mature-rated drama and thriller series to retain adult subscribers."
        )
    },
    {
        "title": "Develop Franchise Universes",
        "detail": (
            "Top directors appear repeatedly — building franchises increases brand stickiness. "
            "Recommendation: Invest in universe-building content (sequels, prequels, spin-offs)."
        )
    }
]

for i, rec in enumerate(recommendations, 1):
    print(f"\n  {i}. {rec['title']}")
    print(f"     {rec['detail']}")


# ─────────────────────────────────────────────────────────────────
#  EXPORT JSON DATA FOR DASHBOARD
# ─────────────────────────────────────────────────────────────────
print("\n" + "="*60)
print("  EXPORTING DATA FOR DASHBOARD")
print("="*60)

dashboard_data = {
    "summary": {
        "total":  int(len(df)),
        "movies": int(type_counts.get('Movie', 0)),
        "shows":  int(type_counts.get('Tv Show', type_counts.get('TV Show', 0))),
        "countries": int(df['primary_country'].nunique()),
        "genres":    int(all_genres.nunique()),
    },
    "type_distribution": {
        "labels": list(type_counts.index),
        "values": [int(v) for v in type_counts.values],
    },
    "top_genres": {
        "labels": list(top_genres.index),
        "values": [int(v) for v in top_genres.values],
    },
    "top_countries": {
        "labels": list(top_countries.index[:10]),
        "values": [int(v) for v in top_countries.values[:10]],
    },
    "yearly_growth": {
        "labels": [int(y) for y in yearly['year'].tolist()],
        "values": [int(v) for v in yearly['count'].tolist()],
    },
    "type_trend": {
        "years": [int(y) for y in type_year.index.tolist()],
        "series": {col: [int(v) for v in type_year[col].tolist()] for col in type_year.columns}
    },
    "rating_distribution": {
        "labels": list(rating_counts.index),
        "values": [int(v) for v in rating_counts.values],
    },
    "monthly_pattern": {
        "labels": list(monthly.index),
        "values": [int(v) for v in monthly.values],
    },
    "recommendations": recommendations,
}

json_path = os.path.join(DASH_DIR, "data.json")
with open(json_path, 'w', encoding='utf-8') as f:
    json.dump(dashboard_data, f, indent=2, ensure_ascii=False)
print(f"  ✔ Dashboard data saved to {json_path}")

print("\n" + "="*60)
print("  ALL STEPS COMPLETE ✔")
print(f"  Charts saved to : {OUTPUT_DIR}")
print(f"  Dashboard data  : {json_path}")
print("="*60 + "\n")
