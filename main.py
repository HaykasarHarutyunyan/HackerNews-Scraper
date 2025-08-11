import requests
from bs4 import BeautifulSoup
import pandas as pd

def scrape_all_pages_to_excel(max_pages=31, output_file='hackernews_titles.xlsx'):
    base_url = "https://news.ycombinator.com/news?p="
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/115.0 Safari/537.36'
    }

    page = 1
    all_titles = []

    while page <= max_pages:
        url = base_url + str(page)
        response = requests.get(url, headers=headers)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, 'html.parser')
        titlelines = soup.find_all('td', class_='title')

        if not titlelines:
            break

        for td in titlelines:
            a_tag = td.find('a')
            if a_tag and a_tag.text.strip() != "More":
                all_titles.append((a_tag.text.strip(), a_tag['href']))

        more_link = soup.find('a', string='More')
        if not more_link:
            break

        page += 1

    df = pd.DataFrame(all_titles, columns=['Name', 'Url'])
    df.insert(0, 'Number', range(1, len(df) + 1))
    df.to_excel(output_file, index=False)

if __name__ == "__main__":
    scrape_all_pages_to_excel()
