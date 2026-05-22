import requests
from bs4 import BeautifulSoup

class GlobalNewsScraper:
    def __init__(self):
        # Using more stable and public RSS feeds
        self.sources = {
            "Yahoo Finance (Economy)": "https://finance.yahoo.com/news/rssindex",
            "CNBC (Economy)": "https://search.cnbc.com/rs/search/combinedcms/view.xml?partnerId=401&id=10000664",
            "MarketWatch (Macro)": "http://feeds.marketwatch.com/marketwatch/marketpulse/"
        }
        self.headers = {
            "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
        }

    def get_global_news(self, limit=5):
        all_news = []
        for name, url in self.sources.items():
            try:
                response = requests.get(url, headers=self.headers, timeout=10)
                response.raise_for_status()
                soup = BeautifulSoup(response.content, "xml")
                
                items = soup.find_all("item")
                for item in items[:limit]:
                    all_news.append({
                        "source": name,
                        "title": item.title.text if item.title else "",
                        "link": item.link.text if item.link else "",
                        "description": item.description.text if item.description else "",
                        "type": "Global Macro"
                    })
            except Exception as e:
                print(f"Error fetching from {name}: {e}")
        
        return all_news

if __name__ == "__main__":
    scraper = GlobalNewsScraper()
    news = scraper.get_global_news()
    for item in news:
        print(f"[{item['source']}] {item['title']}")
