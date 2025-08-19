import pandas as pd
from .config import PROCESSED_DIR, OUTPUT_CSV

def clean_rows(rows: list[dict]) -> pd.DataFrame:
    """Basic cleaning and CSV export."""
    df = pd.DataFrame(rows)

    if df.empty:
        # In case site structure changed or no data found
        df = pd.DataFrame(columns=["text", "author", "tags"])
        df.to_csv(OUTPUT_CSV, index=False)
        return df

    # Normalize quotation marks and whitespace
    df["text"] = (
        df["text"]
        .str.replace("\u201c", '"', regex=False)  # left smart quote
        .str.replace("\u201d", '"', regex=False)  # right smart quote
        .str.strip()
    )
    df["author"] = df["author"].str.strip()

    # Deduplicate
    df = df.drop_duplicates(subset=["text", "author"])

    # Save to CSV
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    df.to_csv(OUTPUT_CSV, index=False)
    return df
