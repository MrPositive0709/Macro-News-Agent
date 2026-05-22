import requests
from bs4 import BeautifulSoup
from datetime import datetime

class CafeFScraper:
    def __init__(self):
        self.url = "https://cafef.vn/vi-mo-dau-tu.rss"
        self.headers = {
            "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
        }

    def get_latest_news(self, limit=10):
        try:
            response = requests.get(self.url, headers=self.headers)
            response.raise_for_status()
            soup = BeautifulSoup(response.content, "xml")
            
            news_items = []
            articles = soup.find_all("item")
            
            for article in articles[:limit]:
                title = article.title.text if article.title else ""
                link = article.link.text if article.link else ""
                description = article.description.text if article.description else ""
                if link and not link.startswith("http"):
                    link = "https://cafef.vn" + link
                
                desc_tag = article.find("p", class_="sapo") or article.find("span", class_="sapo")
                description = desc_tag.text.strip() if desc_tag else ""
                
                news_items.append({
                    "source": "CafeF",
                    "title": title,
                    "link": link,
                    "description": description,
                    "type": "Vietnam Macro"
                })
            
            return news_items
        except Exception as e:
            print(f"Error scraping CafeF: {e}")
            return []

if __name__ == "__main__":
    scraper = CafeFScraper()
    news = scraper.get_latest_news(limit=5)
    for i, item in enumerate(news, 1):
        print(f"{i}. {item['title']}")
        print(f"   Link: {item['link']}\n")
