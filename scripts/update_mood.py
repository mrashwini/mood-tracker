import sqlite3
import json
from collections import Counter

DB_NAME = "moods.db"

conn = sqlite3.connect(DB_NAME)
c = conn.cursor()
c.execute("SELECT mood FROM moods ORDER BY date DESC LIMIT 7")
moods = [row[0] for row in c.fetchall()]
conn.close()

if moods:
    most_common = Counter(moods).most_common(1)[0][0]
else:
    most_common = "No data"

with open("mood_stats.json", "w") as f:
    json.dump({"mood_of_the_day": most_common}, f)
