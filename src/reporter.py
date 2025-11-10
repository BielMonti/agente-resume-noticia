def build_html_report(items):
    html = "<html><body>"
    html += "<h1>Resumo de Notícias</h1>"
    for it in items:
        html += f"<h2><a href='{it['link']}'>{it['title']}</a></h2>"
        html += f"<p>{it['summary']}</p>"
        html += "<hr>"
    html += "</body></html>"
    return html
