"""
Generate a realistic synthetic Netflix dataset that mirrors
the real Kaggle netflix_titles.csv schema exactly.
Run this once to create data/netflix_titles.csv
"""
import csv, random, os
from datetime import datetime, timedelta

random.seed(42)
BASE = os.path.dirname(os.path.abspath(__file__))
OUT  = os.path.join(BASE, "data", "netflix_titles.csv")
os.makedirs(os.path.dirname(OUT), exist_ok=True)

# ── Reference pools ────────────────────────────────────────────────
TYPES   = ["Movie"] * 60 + ["TV Show"] * 40

GENRES  = [
    "International Movies", "Dramas", "Comedies", "Action & Adventure",
    "Documentaries", "Independent Movies", "Thrillers", "Children & Family Movies",
    "Romantic Movies", "Sci-Fi & Fantasy", "Horror Movies", "Anime Features",
    "International TV Shows", "Crime TV Shows", "Reality TV", "Docuseries",
    "Stand-Up Comedy", "Anime Series", "British TV Shows", "Korean TV Shows",
    "Spanish-Language TV Shows", "Teen TV Shows", "Kids' TV",
    "Classic Movies", "Cult Movies", "Sports Movies", "LGBTQ Movies",
    "Music & Musicals", "Faith & Spirituality", "Science & Nature TV"
]

COUNTRIES = [
    "United States", "India", "United Kingdom", "Canada", "France",
    "Japan", "South Korea", "Spain", "Mexico", "Brazil",
    "Australia", "Germany", "Turkey", "Nigeria", "Argentina",
    "Italy", "Egypt", "Philippines", "Thailand", "China"
]
COUNTRY_WEIGHTS = [30,18,8,5,4,4,4,3,3,3,2,2,2,2,2,2,1,1,1,1]

RATINGS = ["TV-MA","TV-14","TV-PG","TV-Y7","TV-G","R","PG-13","PG","G","NR","Not Rated"]
RATING_W = [28,22,12,8,5,9,7,4,2,2,1]

DIRECTORS = [
    "Rajiv Chilaka","Raúl Campos","Jan Suter","Marcus Raboy","Jay Karas",
    "Cathy Garcia-Molina","Martin Scorsese","Steven Spielberg","Aamir Khan",
    "Nora Ephron","Bong Joon-ho","Park Chan-wook","Hayao Miyazaki",
    "Alfonso Cuarón","Pedro Almodóvar","Lulu Wang","Greta Gerwig",
    "Denis Villeneuve","Jordan Peele","Ava DuVernay", None, None, None
]

DURATIONS_MOVIE = [f"{x} min" for x in range(70,190,5)]
DURATIONS_SHOW  = [f"{x} Season{'s' if x>1 else ''}" for x in range(1,8)]

# ── Helper functions ───────────────────────────────────────────────
def rand_date(start_year=2008, end_year=2021):
    start = datetime(start_year, 1, 1)
    end   = datetime(end_year, 12, 31)
    delta = (end - start).days
    d = start + timedelta(days=random.randint(0, delta))
    return d.strftime("%B %-d, %Y") if os.name != 'nt' else d.strftime("%B {}, %Y".format(d.day))

def rand_genres(n=2):
    chosen = random.sample(GENRES, k=min(n, len(GENRES)))
    return ", ".join(chosen)

def rand_country():
    return random.choices(COUNTRIES, weights=COUNTRY_WEIGHTS, k=1)[0]

def rand_rating():
    return random.choices(RATINGS, weights=RATING_W, k=1)[0]

TITLES_POOL = [
    "The Crown","Stranger Things","Money Heist","Dark","Squid Game",
    "Breaking Bad","Narcos","The Witcher","Ozark","Mindhunter",
    "Black Mirror","House of Cards","Daredevil","Peaky Blinders","Sex Education",
    "Bridgerton","Shadow & Bone","The Umbrella Academy","Cobra Kai","Virgin River",
    "Sacred Games","Delhi Crime","Mirzapur","Panchayat","Scam 1992",
    "Ertugrul","The Family Man","Ludo","Raat Akeli Hai","Masaba Masaba",
    "Extraction","Bird Box","The Irishman","Marriage Story","Roma",
    "Klaus","Over the Moon","The Mitchell vs the Machines","Enola Holmes",
    "Army of the Dead","Army of Thieves","Red Notice","The Old Guard",
    "6 Underground","The Two Popes","Malcolm & Marie","Mank","tick tick BOOM",
    "The Power of the Dog","Don't Look Up","Munich","Hustle","The Adam Project",
    "Spenser Confidential","Project Power","The Night Agent","Luther Fallen Sun",
    "Knives Out","Glass Onion","Troll","All Quiet on the Western Front",
    "Guillermo del Toro Cabinet of Curiosities","Wednesday","Emily in Paris",
    "Fate The Winx Saga","Never Have I Ever","Locke & Key","Cursed",
    "The Queen's Gambit","Cheer","Making a Murderer","Tiger King",
    "Our Planet","Abstract","Chef's Table","Explained","Formula 1",
    "Last Chance U","High Score","The Last Dance","Fyre","Bad Vegan",
    "The Tinder Swindler","Don't F**k with Cats","American Murder",
    "The Pharmacist","Seaspiracy","14 Peaks","Return to Space","My Octopus Teacher",
    "Crip Camp","American Factory","Period End of Sentence","Icarus",
    "Knock Down the House","Miss Americana","Taylor Swift Folklore","Dave Chappelle",
    "John Mulaney Kid Gorgeous","Hannah Gadsby Nanette","Bo Burnham Inside",
    "Ali Wong Baby Cobra","Wanda Sykes I'm A Be Me","Patton Oswalt I Love Everything",
    "The Kissing Booth","To All the Boys","Sierra Burgess","Let It Snow",
    "A Christmas Prince","Holiday in the Wild","Love Hard","Single All the Way",
    "Marriage or Mortgage","Indian Matchmaking","Too Hot to Handle",
    "Love is Blind","The Circle","Selling Sunset","Bling Empire",
    "Get Organized with the Home Edit","Tidying Up with Marie Kondo",
    "Queer Eye","Nailed It","Is It Cake","Floor Is Lava",
]

def gen_title(i):
    if i < len(TITLES_POOL):
        return TITLES_POOL[i]
    return f"Title {i+1}"

# ── Generate rows ──────────────────────────────────────────────────
NUM = 8807   # same as real dataset
rows = []
for i in range(NUM):
    t = random.choice(TYPES)
    dur = random.choice(DURATIONS_MOVIE if t == "Movie" else DURATIONS_SHOW)
    rows.append({
        "show_id"    : f"s{i+1}",
        "type"       : t,
        "title"      : gen_title(i),
        "director"   : random.choice(DIRECTORS) or "",
        "cast"       : "" if random.random()<0.1 else "Actor A, Actor B, Actor C",
        "country"    : "" if random.random()<0.05 else rand_country(),
        "date_added" : rand_date(),
        "release_year": random.randint(1990, 2021),
        "rating"     : rand_rating(),
        "duration"   : dur,
        "listed_in"  : rand_genres(random.randint(1,3)),
        "description": "A compelling story that captivates audiences worldwide.",
    })

with open(OUT, 'w', newline='', encoding='utf-8') as f:
    writer = csv.DictWriter(f, fieldnames=rows[0].keys())
    writer.writeheader()
    writer.writerows(rows)

print(f"✔ Generated {NUM:,} rows → {OUT}")
