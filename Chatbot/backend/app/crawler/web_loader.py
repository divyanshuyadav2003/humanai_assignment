

import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse


class WebLoader:
    """
    Responsible for crawling a website and extracting raw textual content
    from HTML pages only.
    """

    def __init__(self, base_url: str, max_pages: int = 10, timeout: int = 10):
        self.base_url = base_url
        self.max_pages = max_pages
        self.timeout = timeout
        self.visited_urls = set()

    def _is_valid_url(self, url: str) -> bool:
        parsed_base = urlparse(self.base_url)
        parsed_url = urlparse(url)
        return parsed_url.scheme in ("http", "https") and parsed_url.netloc == parsed_base.netloc

    def _fetch_page(self, url: str) -> str:
        response = requests.get(url, timeout=self.timeout)
        response.raise_for_status()
        return response.text

    def _extract_links(self, soup: BeautifulSoup) -> list[str]:
        links = set()
        for tag in soup.find_all("a", href=True):
            href = tag.get("href")
            full_url = urljoin(self.base_url, href)
            if self._is_valid_url(full_url):
                links.add(full_url)
        return list(links)

    def _extract_text(self, html: str) -> str:
        soup = BeautifulSoup(html, "html.parser")

        # Remove scripts, styles, and noscript tags
        for tag in soup(["script", "style", "noscript"]):
            tag.decompose()

        return soup.get_text(separator=" ", strip=True)

    def crawl(self) -> list[dict]:
        """
        Crawl the website and return extracted raw text with metadata.
        """
        results = []
        queue = [self.base_url]

        while queue and len(self.visited_urls) < self.max_pages:
            current_url = queue.pop(0)

            if current_url in self.visited_urls:
                continue

            try:
                html = self._fetch_page(current_url)
                soup = BeautifulSoup(html, "html.parser")

                text = self._extract_text(html)
                title = soup.title.string.strip() if soup.title and soup.title.string else ""

                results.append({
                    "url": current_url,
                    "title": title,
                    "text": text
                })

                self.visited_urls.add(current_url)

                for link in self._extract_links(soup):
                    if link not in self.visited_urls and link not in queue:
                        queue.append(link)

            except Exception:
                # Skip pages that fail to load
                self.visited_urls.add(current_url)
                continue

        return results