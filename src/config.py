import os
from dotenv import load_dotenv

# Carrega as variáveis do arquivo .env
load_dotenv()

# ======== Fontes de notícias (RSS) =========
RSS_FEEDS = [
    "https://g1.globo.com/rss/g1/",
    "https://feeds.folha.uol.com.br/emcimadahora/rss091.xml"
]

SCRAPER_TARGETS = [
    # exemplo: ("https://example.com/section", "CSS_SELECTOR_FOR_ARTICLE_LINKS")
]

SMTP = {
    "HOST": os.getenv("SMTP_HOST", "smtp.gmail.com"),
    "PORT": int(os.getenv("SMTP_PORT", "587")),
    "USER": os.getenv("SMTP_USER"),
    "PASS": os.getenv("SMTP_PASS")
}

EMAIL_FROM = os.getenv("EMAIL_FROM", SMTP["USER"])
EMAIL_TO = os.getenv("EMAIL_TO",)
SCHEDULE = os.getenv("SCHEDULE", "daily")
USE_SUMMARIZER = os.getenv("USE_SUMMARIZER", "sumy")
