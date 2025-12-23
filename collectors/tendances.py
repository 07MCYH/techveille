# collectors/tendances.py
import feedparser
from storage.database import get_connection

def collect_tendances():
    print("[Collecte] Tendances tech")

    feed = feedparser.parse("https://techcrunch.com/feed/")
    conn = get_connection()
    cur = conn.cursor()

    for entry in feed.entries[:5]:
        cur.execute(
            "INSERT INTO trends (title, summary) VALUES (?, ?)",
            (entry.title, entry.summary)
        )

    conn.commit()
    conn.close()
