import logging
from .scraper import scrape_all
from .clean import clean_rows
from .config import OUTPUT_CSV

def _setup_logging():
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)s: %(message)s",
    )

def main():
    _setup_logging()
    rows = scrape_all()
    df = clean_rows(rows)
    logging.info("Saved %d rows to %s", len(df), OUTPUT_CSV)

if __name__ == "__main__":
    main()
