from pathlib import Path

# -------- Project paths --------
ROOT_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT_DIR / "data"
RAW_DIR = DATA_DIR / "raw"
PROCESSED_DIR = DATA_DIR / "processed"
LOGS_DIR = ROOT_DIR / "logs"

# Create folders if they don't exist
for _d in (DATA_DIR, RAW_DIR, PROCESSED_DIR, LOGS_DIR):
    _d.mkdir(parents=True, exist_ok=True)

# -------- Target website (practice) --------
BASE_URL = "http://quotes.toscrape.com"
START_URL = f"{BASE_URL}/"

# -------- Networking --------
HEADERS = {
    "User-Agent": "Mozilla/5.0 (compatible; WebScrapingStarter/1.0; +https://example.com/bot)"
}
REQUEST_TIMEOUT = 15  # seconds
DELAY_MIN = 1.0
DELAY_MAX = 2.0

# Save raw HTML for each page (helps debugging/auditing)
SAVE_RAW_HTML = True

# -------- Outputs --------
OUTPUT_CSV = PROCESSED_DIR / "quotes.csv"
