
# Placeholder downloader.
# Fill URLS with official IRCC endpoints when you're ready.

from pathlib import Path
import requests

RAW = Path("data/raw")
RAW.mkdir(parents=True, exist_ok=True)

URLS = {
    # Example keys (replace with real links):
    # "ee_rounds_html": "https://www.canada.ca/.../express-entry-rounds.html",
    # "study_permits_csv": "https://open.canada.ca/.../download",
    # "pgwp_csv": "https://open.canada.ca/.../download",
}

def fetch(name: str, url: str):
    print(f"Downloading {name} from {url}")
    resp = requests.get(url, timeout=60)
    resp.raise_for_status()
    suffix = ".html" if url.endswith(".html") else ".csv"
    out = RAW / f"{name}{suffix}"
    out.write_bytes(resp.content)
    print("Saved", out)

def main():
    if not URLS:
        print("No URLs configured yet. Edit src/00_download.py and add sources to URLS.")
        return
    for n, u in URLS.items():
        fetch(n, u)

if __name__ == "__main__":
    main()
