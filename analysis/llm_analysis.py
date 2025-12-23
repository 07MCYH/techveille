# analysis/llm_analysis.py
import subprocess
from storage.database import get_connection

def analyze_reviews():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT text FROM reviews")
    reviews = [r[0] for r in cur.fetchall()]
    conn.close()

    if not reviews:
        return "Aucun avis à analyser."

    prompt = f"""
Analyse ces avis clients.
- détecte les avis négatifs
- indique s'il y a un risque viral
Avis:
{reviews}
"""

    result = subprocess.run(
        ["ollama", "run", "mistral"],
        input=prompt,
        text=True,
        capture_output=True
    )

    return result.stdout
