# pipeline.py
from collectors.concurrents import collect_concurrents
from collectors.tendances import collect_tendances
from collectors.avis import collect_avis
from analysis.llm_analysis import analyze_reviews
from storage.database import init_db
from alertes import send_email

def run_pipeline():
    print("▶ Pipeline démarré")

    init_db()
    collect_concurrents()
    collect_tendances()
    collect_avis()

    analysis = analyze_reviews()

    send_email(
        "📊 Analyse avis clients – TechBoutique",
        analysis
    )

    print("▶ Pipeline terminé")
