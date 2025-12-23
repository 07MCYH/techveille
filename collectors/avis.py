# collectors/avis.py
from storage.database import get_connection

def collect_avis():
    print("[Collecte] Avis clients")

    fake_reviews = [
        ("Forum", "Produit défectueux après deux jours"),
        ("Twitter", "Très bon rapport qualité prix"),
        ("Forum", "Service client catastrophique")
    ]

    conn = get_connection()
    cur = conn.cursor()

    for source, text in fake_reviews:
        cur.execute(
            "INSERT INTO reviews (source, text) VALUES (?, ?)",
            (source, text)
        )

    conn.commit()
    conn.close()
