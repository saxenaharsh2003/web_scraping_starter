import time
import random
import logging
import requests
from bs4 import BeautifulSoup

from .config import (
    START_URL, BASE_URL, HEADERS, REQUEST_TIMEOUT,
    RAW_DIR, SAVE_RAW_HTML, DELAY_MIN, DELAY_MAX
)

def _save_raw_html(html: str, page_num: int) -> None:
    if not SAVE_RAW_HTML:
        return
    f = RAW_DIR / f"page_{page_num:03d}.html"
    f.write_text(html, encoding="utf-8")

def _get_soup(session: requests.Session, url: str) -> BeautifulSoup:
    resp = session.get(url, timeout=REQUEST_TIMEOUT)
    resp.raise_for_status()
    return BeautifulSoup(resp.text, "lxml"), resp.text

def _parse_quotes(soup: BeautifulSoup) -> list[dict]:
    """Extract quote records from a page soup."""
    rows = []
    for q in soup.select("div.quote"):
        text_el = q.select_one("span.text")
        author_el = q.select_one("small.author")
        tags = [t.get_text(strip=True) for t in q.select("div.tags a.tag")]
        if not text_el or not author_el:
            continue
        rows.append(
            {
                "text": text_el.get_text(strip=True),
                "author": author_el.get_text(strip=True),
                "tags": ",".join(tags),
            }
        )
    return rows

def _next_page_url(soup: BeautifulSoup) -> str | None:
    nxt = soup.select_one("li.next > a")
    if nxt and nxt.get("href"):
        return f"{BASE_URL}{nxt['href']}"
    return None

def scrape_all() -> list[dict]:
    """Scrape all pages and return a list of dict rows."""
    session = requests.Session()
    session.headers.update(HEADERS)

    url = START_URL
    page = 1
    all_rows: list[dict] = []

    while url:
        logging.info("Fetching %s", url)
        soup, html = _get_soup(session, url)

        if SAVE_RAW_HTML:
            _save_raw_html(html, page)

        rows = _parse_quotes(soup)
        logging.info("Parsed %d rows on page %d", len(rows), page)
        all_rows.extend(rows)

        url = _next_page_url(soup)
        page += 1

        # Polite delay to avoid hammering the server
        time.sleep(random.uniform(DELAY_MIN, DELAY_MAX))

    return all_rows
