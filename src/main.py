from collectors.rss_collector import fetch_from_rss
from preprocessing import clean_html, simple_normalize
from summarizers.simple_summarizer import summarize_text
from reporter import build_html_report
from mailer import send_email
from config import RSS_FEEDS


# ======== Função principal que roda UMA VEZ =========
def run_once():
    print("🔄 Coletando notícias...")
    raw = fetch_from_rss(RSS_FEEDS, max_items_per_feed=5)

    processed = []
    for a in raw:
        text = clean_html(a["content"])
        text = simple_normalize(text)
        summary = summarize_text(text, ratio=0.2)
        processed.append({
            "title": a["title"],
            "link": a["link"],
            "summary": summary
        })

    report = build_html_report(processed)
    send_email("Resumo diário de notícias", report)
    print("✅ E-mail enviado com sucesso!")

# ======== Execução direta (rodar uma vez) =========
if __name__ == "__main__":
    # Se quiser só rodar uma vez (sem agendar), descomente:
    run_once()

    # ======== Agendamento com APScheduler =========
    #from apscheduler.schedulers.blocking import BlockingScheduler

    #scheduler = BlockingScheduler()
    # executa todo dia às 08:00 da manhã
    #scheduler.add_job(run_once, 'cron', hour=8, minute=0)

    #print("⏰ Agendador iniciado. O agente rodará todos os dias às 08:00.")
    #try:
    #    scheduler.start()
    #except (KeyboardInterrupt, SystemExit):
    #    print("🛑 Agendador finalizado.")
