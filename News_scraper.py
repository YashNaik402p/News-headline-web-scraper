import requests
import time
from bs4 import BeautifulSoup
from datetime import datetime


URL="https://www.bbc.com/"
ATTEMPTS=3
DELAY=5
FILE_NAME="Headlines.txt"
HEADERS = {
    "User-Agent": "Mozilla/5.0"
}
def news_headline_scraper():
    try:
        count=1
        for _ in range(ATTEMPTS):
            response=requests.get(URL,headers=HEADERS,timeout=10)
            if response.status_code==200:
                break
            time.sleep(DELAY)
        if response.status_code != 200:
            print(f"Request Failed. Status code={response.status_code}")
            return
    except requests.RequestException as e:
        print(f"Request Error: {e}")
        return
    soup=BeautifulSoup(response.text,"html.parser")
    headlines=soup.find_all("h2",attrs={"data-testid": "card-headline"})
    try:
        with open(FILE_NAME, "a") as file:
            for headline in headlines:
                section = headline.find_parent("section")
                if section and section.get("data-analytics_group_name") == "Discover More from the BBC":
                    continue
                file.write(f"{count}.{headline.text}\n\n")
                count+=1
        print(f"Scraped {count-1} Headlines.")
    except Exception as e:
        print(f"Error in scraping={e}")

def main():
    print("Started Scraping...")
    with open(FILE_NAME, "a") as file:
                file.write(f"Date={datetime.now()}\n\n")
    news_headline_scraper()
   
if __name__=="__main__":
    main()

