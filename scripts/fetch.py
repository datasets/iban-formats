"""Download schwifty's IBAN registry (generated from SWIFT's IBAN Registry, plus its overwrite file for countries that
use IBANs outside the SWIFT registry), schwifty's licence, and core/country-codes for country names, into archive/.

    python3 scripts/fetch.py
"""
import pathlib, urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
RAW = "https://raw.githubusercontent.com/"
FILES = {
    "schwifty-iban-generated.json": "mdomke/schwifty/main/schwifty/iban_registry/generated.json",
    "schwifty-iban-overwrite.json": "mdomke/schwifty/main/schwifty/iban_registry/overwrite.json",
    "schwifty-LICENSE.txt": "mdomke/schwifty/main/LICENSE",
    "country-codes.csv": "datasets/country-codes/main/data/country-codes.csv",
}

for name, path in FILES.items():
    req = urllib.request.Request(RAW + path, headers={"User-Agent": "datahub.io data bot"})
    with urllib.request.urlopen(req, timeout=60) as r:
        (ROOT / "archive" / name).write_bytes(r.read())
