import anthropic
from dotenv import load_dotenv
from pathlib import Path

from app.models import JobAd

load_dotenv()
client = anthropic.Anthropic()

SYSTEM_PROMPT = """Du analysierst Stellenanzeigen und extrahierst strukturierte Daten.

Allgemeine Regeln:
- Erfinde nichts. Wenn eine Information fehlt, setze das Feld auf null.
- Wenn sich Angaben widersprechen, setze das Feld auf null.

Felder:
- salary_min / salary_max: Jahresbruttogehalt in Euro als ganze Zahl.
  Monatsgehälter mit 12 multiplizieren.
- remote: true bei Remote oder Hybrid, false bei reiner Präsenz.
- skills: NUR konkrete Technologien und Tools, kurz
  (z. B. "Python", "Docker", "PostgreSQL"). Keine allgemeinen Begriffe.
  Wenn keine genannt werden: leere Liste.
- topics: allgemeine Themen und Aufgabenbereiche der Stelle, kurz
  (z. B. "Machine Learning", "Datenschutz", "Web Development").
"""



def analyze_job_ad(text: str) -> JobAd:
    """Send a job description to Claude
    and return the structured data as a JobAd object."""
    response = client.messages.parse(
        model="claude-opus-5-5",
        max_tokens=4000,
        system=SYSTEM_PROMPT,
        messages=[{"role": "user", "content": text}],
        output_format=JobAd,
    )
    return response.parsed_output

if __name__ == "__main__":
    text = Path("examples/job_ad_1.txt").read_text()
    job = analyze_job_ad(text)
    print(job.model_dump_json(indent=2))
