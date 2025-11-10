import feedparser
from typing import List, Dict

def fetch_from_rss(feeds: List[str], max_items_per_feed=10) -> List[Dict]:
    articles = []
    for url in feeds:
        d = feedparser.parse(url)
        for entry in d.entries[:max_items_per_feed]:
            articles.append({
                "title": entry.get("title"),
                "link": entry.get("link"),
                "published": entry.get("published", ""),
                "content": entry.get("summary", "") or entry.get("content", [{"value": ""}])[0]["value"]
            })
    return articles
