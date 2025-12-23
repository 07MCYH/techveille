# main.py
from datetime import datetime
import schedule
import time
from pipeline import run_pipeline
from alertes import send_email

send_email(
    "🚀 Agent TechBoutique démarré",
    f"L'agent est lancé sur EC2 à {datetime.now()}"
)

run_pipeline()

schedule.every().day.at("08:00").do(run_pipeline)

print("Agent de veille TechBoutique en cours d'exécution...")

while True:
    schedule.run_pending()
    time.sleep(60)
