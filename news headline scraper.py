import requests
from bs4 import BeautifulSoup

def scrape_toi_headlines(output_file="toi_headlines.txt", max_count=50):
    URL = "https://timesofindia.indiatimes.com/"
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
    }
    resp = requests.get(URL, headers=headers)
    resp.raise_for_status()

    soup = BeautifulSoup(resp.text, "html.parser")

  
   
    h2s = soup.find_all("h2")
    
    h3s = soup.find_all("h3")

    headlines = []
    for tag in (h2s + h3s):
        text = tag.get_text(strip=True)
        if text:
            
            headlines.append(text)

    
    seen = set()
    unique = []
    for h in headlines:
        if h not in seen:
            seen.add(h)
            unique.append(h)
        if len(unique) >= max_count:
            break

    
    with open(output_file, "w", encoding="utf-8") as f:
        for idx, h in enumerate(unique, start=1):
            f.write(f"{idx}. {h}\n")

    print(f" Scraped {len(unique)} headlines to `{output_file}`")

if __name__ == "__main__":
    scrape_toi_headlines()
