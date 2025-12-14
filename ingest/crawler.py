import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse
import argparse
import time

def crawl(base_url):
    """
    Crawls a Docusaurus book and extracts the content from each page.

    Args:
        base_url: The base URL of the Docusaurus book.

    Returns:
        A list of dictionaries, where each dictionary contains the URL and content of a page.
    """
    pages = []
    urls_to_visit = {base_url}
    visited_urls = set()
    base_netloc = urlparse(base_url).netloc

    while urls_to_visit:
        current_url = urls_to_visit.pop()
        if current_url in visited_urls:
            continue

        print(f"Crawling: {current_url}")
        visited_urls.add(current_url)

        try:
            response = requests.get(current_url)
            response.raise_for_status()
            time.sleep(1) # Be a good crawler citizen
        except requests.exceptions.RequestException as e:
            print(f"Error fetching {current_url}: {e}")
            continue

        soup = BeautifulSoup(response.content, 'html.parser')

        # Extract content from the main article section
        article = soup.find('article')
        if article:
            content = article.get_text(separator=' ', strip=True)
            title_tag = soup.find('h1')
            title = title_tag.get_text(strip=True) if title_tag else 'No Title'
            pages.append({'url': current_url, 'content': content, 'title': title})

        # Find all links and add them to the queue if they are on the same domain
        for link in soup.find_all('a', href=True):
            href = link['href']
            # Make the URL absolute
            absolute_url = urljoin(current_url, href)
            # Parse the URL to remove fragments
            parsed_url = urlparse(absolute_url)
            absolute_url_no_fragment = parsed_url._replace(fragment="").geturl()

            # Check if the link is on the same domain and hasn't been visited
            if urlparse(absolute_url_no_fragment).netloc == base_netloc and absolute_url_no_fragment not in visited_urls:
                urls_to_visit.add(absolute_url_no_fragment)

    return pages

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Crawl a Docusaurus book and extract content.')
    parser.add_argument('--base-url', required=True, help='The base URL of the Docusaurus book.')
    args = parser.parse_args()

    crawled_pages = crawl(args.base_url)
    print(f"\n--- Crawled {len(crawled_pages)} pages. ---")
    for page in crawled_pages:
        print(f"URL: {page['url']}")
        print(f"Title: {page['title']}")
        print(f"Content length: {len(page['content'])}")
        print("-" * 20)