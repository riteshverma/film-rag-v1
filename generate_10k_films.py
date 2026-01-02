import csv
import random
from datetime import datetime

random.seed(42)

TOTAL = 10_000
CURRENT_YEAR = datetime.now().year

genres = [
    "Action", "Comedy", "Family Drama", "Romance",
    "Social Drama", "Political Drama", "Crime", "Thriller"
]

windows = [
    "Non-festive", "Chhath", "Diwali", "Independence Day",
    "Republic Day", "Summer", "Monsoon"
]

star_powers = ["Low", "Medium", "High"]

notes_pool = {
    "Hit": [
        "Strong word-of-mouth",
        "Festival release advantage",
        "Repeat audience due to music and dialogues",
        "Mass connect in single screens"
    ],
    "Flop": [
        "Weak promotion",
        "Poor second-week hold",
        "Urban storytelling mismatch",
        "Low music recall"
    ]
}

def weighted_year():
    return random.choices(
        range(2010, CURRENT_YEAR + 1),
        weights=[1 if y < 2016 else 3 if y < 2020 else 6 for y in range(2010, CURRENT_YEAR + 1)]
    )[0]

rows = []

for i in range(1, TOTAL + 1):
    film_id = f"F{i:05d}"
    name = f"Film_{i}"
    year = weighted_year()
    star = random.choices(star_powers, weights=[4, 4, 2])[0]
    genre = random.choice(genres)
    window = random.choices(windows, weights=[5, 2, 2, 2, 1, 2, 1])[0]

    screens = random.randint(40, 120) if star == "Low" else \
              random.randint(80, 180) if star == "Medium" else \
              random.randint(150, 300)

    budget = round(random.uniform(3, 40), 1)

    # Outcome logic (this is key)
    hit_probability = 0.25
    if star == "High":
        hit_probability += 0.15
    if window in {"Chhath", "Diwali"}:
        hit_probability += 0.15
    if genre in {"Action", "Comedy", "Family Drama"}:
        hit_probability += 0.10

    is_hit = random.random() < hit_probability

    if is_hit:
        roi = round(random.uniform(25, 150), 1)
        status = "Hit"
        gross = round(budget * (1 + roi / 100), 1)
        notes = random.choice(notes_pool["Hit"])
    else:
        roi = round(random.uniform(-90, -5), 1)
        status = "Flop"
        gross = round(budget * (1 + roi / 100), 1)
        notes = random.choice(notes_pool["Flop"])

    rows.append([
        film_id, name, year, star, genre, window,
        screens, budget, gross, roi, status, notes
    ])

with open("films_bihar_jharkhand_10k.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow([
        "film_id","name","year","star_power","genre",
        "window","screens","budget","gross","roi","status","notes"
    ])
    writer.writerows(rows)

print("✅ Generated films_bihar_jharkhand_10k.csv with 10,000 rows")
