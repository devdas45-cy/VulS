# core/crawler.py

from urllib.parse import urljoin, urlparse
from concurrent.futures import ThreadPoolExecutor
from bs4 import BeautifulSoup
from core.requester import get
from core.utils import info, warning
from config import MAX_DEPTH, MAX_THREADS
import threading


class Crawler:
    def __init__(self, base_url):
        self.base_url = base_url.rstrip("/")
        self.base_domain = urlparse(base_url).netloc
        self.visited = set()
        self.lock = threading.Lock()

    def is_internal(self, url):
        return urlparse(url).netloc == self.base_domain

    def normalize_url(self, current_url, link):
        normalized = urljoin(current_url, link)
        return normalized.split("#")[0].rstrip("/")

    def extract_links(self, url, depth):
        if depth > MAX_DEPTH:
            return []

        response = get(url)
        if not response:
            return []

        soup = BeautifulSoup(response.text, "html.parser")

        found_links = []

        for tag in soup.find_all("a", href=True):
            full_url = self.normalize_url(url, tag["href"])

            if self.is_internal(full_url):
                found_links.append(full_url)

        return found_links

    def crawl(self):
        info("Starting advanced crawling engine...")

        queue = [(self.base_url, 0)]
        self.visited.add(self.base_url)

        with ThreadPoolExecutor(max_workers=MAX_THREADS) as executor:
            while queue:
                current_url, depth = queue.pop(0)

                futures = executor.submit(self.extract_links, current_url, depth)
                links = futures.result()

                for link in links:
                    with self.lock:
                        if link not in self.visited:
                            self.visited.add(link)
                            queue.append((link, depth + 1))

        info(f"Crawling completed. {len(self.visited)} URLs discovered.")
        return list(self.visited)
