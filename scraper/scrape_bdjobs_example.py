# example scraper for educational purposes only.
import requests
from bs4 import BeautifulSoup
import pandas as pd
import time, os

BASE_URL = 'https://www.bdjobs.com'  # example home domain
SEARCH_URL = 'https://www.bdjobs.com/jobsearch.aspx'  # not a guarantee; adjust as needed
OUT = os.path.join('..','data','bd_jobs_sample.csv')

def fetch_sample():
    # This is a minimal template — many job sites use JS and need Selenium.
    params = {'Page':'1'}
    r = requests.get(BASE_URL, timeout=10)
    r.raise_for_status()
    soup = BeautifulSoup(r.text, 'lxml')
    jobs = []
    # Template: find anchors by site structure (user must adapt selectors)
    for a in soup.find_all('a', href=True)[:20]:
        title = a.get_text(strip=True)
        href = a['href']
        jobs.append({'title': title, 'link': href})
    df = pd.DataFrame(jobs)
    os.makedirs(os.path.join('..','data'), exist_ok=True)
    df.to_csv(OUT, index=False)
    print('Saved sample job list to', OUT)

if __name__ == '__main__':
    fetch_sample()
