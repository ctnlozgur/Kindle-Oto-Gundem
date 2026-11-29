import feedparser
from bs4 import BeautifulSoup
from datetime import datetime, timedelta, timezone
import time

def fetch_recent_articles(feeds_config, hours=24):
    cutoff_time = datetime.now(timezone.utc) - timedelta(hours=hours)
    categorized_news = {}

    for group in feeds_config:
        category = group["category"]
        categorized_news[category] = []
        
        for url in group["urls"]:
            feed = feedparser.parse(url)
            for entry in feed.entries:
                # Yayın tarihini kontrol et
                if hasattr(entry, "published_parsed") and entry.published_parsed:
                    pub_date = datetime.fromtimestamp(time.mktime(entry.published_parsed), tz=timezone.utc)
                    if pub_date < cutoff_time:
                        continue
                
                # HTML temizliği
                raw_summary = getattr(entry, "summary", "")
                clean_text = BeautifulSoup(raw_summary, "html.parser").get_text(strip=True)
                
                categorized_news[category].append({
                    "title": entry.title,
                    "link": entry.link,
                    "content": clean_text[:1500]  # Token tasarrufu için kırpma
                })
                
    return categorized_news
