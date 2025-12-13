import requests
from bs4 import BeautifulSoup
import argparse

def crawl(base_url):
    """
    Crawls a Docusaurus book and extracts the content from each page.

    Args:
        base_url: The base URL of the Docusaurus book.

    Returns:
        A list of dictionaries, where each dictionary contains the URL and content of a page.
    """
    pages = []
    
    try:
        response = requests.get(base_url)
        response.raise_for_status()
    except requests.exceptions.RequestException as e:
        print(f"Error fetching {base_url}: {e}")
        return pages

    soup = BeautifulSoup(response.content, 'html.parser')

    # Extract content from the main article section
    article = soup.find('article')
    if article:
        content = article.get_text(separator=' ', strip=True)
        pages.append({'url': base_url, 'content': content})

    return pages

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Crawl a Docusaurus book and extract content.')
    parser.add_argument('--base-url', required=True, help='The base URL of the Docusaurus book.')
    args = parser.parse_args()

    crawled_pages = crawl(args.base_url)
    for page in crawled_pages:
        print(f"URL: {page['url']}")
        print(f"Content length: {len(page['content'])}")
        print("-" * 20)
