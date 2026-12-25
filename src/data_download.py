"""Download the official UCI Online Retail workbook."""
from pathlib import Path
import sys
import requests

DATA_URL = "https://archive.ics.uci.edu/static/public/352/online+retail.zip"
PROJECT_ROOT = Path(__file__).resolve().parents[1]
RAW_DIR = PROJECT_ROOT / "data" / "raw"
ZIP_PATH = RAW_DIR / "online_retail.zip"
EXCEL_PATH = RAW_DIR / "Online Retail.xlsx"


def download_dataset(force: bool = False) -> Path:
    """Download and extract the official UCI dataset, returning the XLSX path."""
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    if EXCEL_PATH.exists() and not force:
        return EXCEL_PATH
    response = requests.get(DATA_URL, timeout=120)
    response.raise_for_status()
    ZIP_PATH.write_bytes(response.content)
    import zipfile
    with zipfile.ZipFile(ZIP_PATH) as archive:
        members = archive.namelist()
        xlsx_member = next((m for m in members if m.lower().endswith('.xlsx')), None)
        if xlsx_member is None:
            raise FileNotFoundError('The UCI archive did not contain an XLSX workbook.')
        with archive.open(xlsx_member) as source, EXCEL_PATH.open('wb') as target:
            target.write(source.read())
    return EXCEL_PATH


if __name__ == "__main__":
    print(f"Downloading official UCI dataset from {DATA_URL}")
    path = download_dataset(force='--force' in sys.argv)
    print(f"Saved to {path} ({path.stat().st_size / 1_000_000:.1f} MB)")
