"""Write datapackage.json (metadata only; data comes from scripts/build.py)."""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
F = lambda name, type_, desc, **kw: {"name": name, "type": type_, "description": desc, **kw}
S = lambda name, desc: F(name, "string", desc)
POS = "Characters of the BBAN (the national part after the country code and check digits), 1-based, e.g. 1-4; blank if not part of the format."
pkg = {
    "name": "iban-formats",
    "title": "IBAN Formats by Country",
    "description": "IBANs run from 15 characters in Norway to 33 in Russia; 27 is the most common length, shared by France, its overseas territories, Italy and Greece among 20 places in SWIFT's registry. The IBAN format of every country and territory that uses one: length, structure, where the bank, branch and account numbers sit, and whether the country is in the SEPA payments zone, for validating account numbers.",
    "status": "monitored",
    "version": "2026.12.0",
    "keywords": [
        "IBAN format by country", "IBAN length", "IBAN validation", "IBAN registry", "BBAN structure",
        "SEPA countries", "bank account number format", "IBAN regex", "international bank account number", "SWIFT IBAN registry CSV",
    ],
    "licenses": [{"name": "other-pd", "title": "Format specifications are facts. Compiled from schwifty (MIT licence, notice in archive/schwifty-LICENSE.txt), which derives them from SWIFT's IBAN Registry.",
                  "path": "https://github.com/mdomke/schwifty/blob/main/LICENSE"}],
    "sources": [
        {"title": "schwifty (Python IBAN/BIC library), IBAN registry files generated from the SWIFT IBAN Registry", "path": "https://github.com/mdomke/schwifty/tree/main/schwifty/iban_registry"},
        {"title": "SWIFT, IBAN Registry", "path": "https://www.swift.com/standards/data-standards/iban-international-bank-account-number"},
        {"title": "core/country-codes (country names)", "path": "https://datahub.io/core/country-codes"},
    ],
    "upkeep": {"mode": "living", "refresh": "monthly", "workflow": ".github/workflows/update.yml", "maxLagDays": 75,
               "gate": {"resources": {"formats-by-country": {"key": ["country_code"], "maxKeyLoss": 0, "minRows": 100}}}},
    "resources": [
        {"path": "data/iban-formats.csv", "name": "formats-by-country", "title": "IBAN format by country", "mediatype": "text/csv", "encoding": "utf-8",
         "schema": {"fields": [
             S("country_code", "ISO 3166-1 alpha-2 code of the country or territory (XK for Kosovo)."),
             S("country", "Country or territory name (core/country-codes, CLDR short name)."),
             S("iban_prefix", "First two letters of its IBANs; territories may use their parent's (Åland Islands: FI)."),
             F("iban_length", "integer", "IBAN length in characters."),
             F("bban_length", "integer", "Length of the national part (BBAN), always IBAN length minus 4."),
             S("iban_format", "IBAN structure in SWIFT notation: n digits, a capital letters, c letters or digits, ! fixed length (e.g. DE2!n8!n10!n)."),
             S("bban_format", "BBAN structure in SWIFT notation."),
             F("in_swift_registry", "boolean", "True if the country or territory is covered by SWIFT's IBAN Registry, directly or through its parent's entry; false for places using IBANs outside it (listed by schwifty)."),
             F("in_sepa_zone", "boolean", "True if the country or territory is in the Single Euro Payments Area (EPC list)."),
             S("bank_code_position", POS), S("branch_code_position", POS), S("account_number_position", POS), S("national_check_digits_position", POS),
         ], "primaryKey": ["country_code"]}},
        {"path": "data/iban-lengths.csv", "name": "iban-lengths", "title": "Countries by IBAN length (SWIFT registry)", "mediatype": "text/csv", "encoding": "utf-8",
         "schema": {"fields": [F("iban_length", "integer", "IBAN length in characters."), F("countries", "integer", "Countries and territories in SWIFT's IBAN Registry with that length.")],
                    "primaryKey": ["iban_length"]}},
    ],
    "views": [{
        "name": "iban-lengths",
        "title": "IBANs run from 15 characters in Norway to 33 in Russia; 27 is the most common length",
        "description": "Number of countries and territories in SWIFT's IBAN Registry by IBAN length, in characters (French overseas territories share France's 27).",
        "resourceName": "iban-lengths",
        "specType": "plot",
        "spec": {
            "height": 300, "marginLeft": 45,
            "x": {"label": "IBAN length (characters)"},
            "y": {"grid": True, "label": "Countries and territories"},
            "marks": [{"type": "barY", "x": "iban_length", "y": "countries", "fill": "#1d4ed8"}],
        },
    }],
}
(ROOT / "datapackage.json").write_text(json.dumps(pkg, indent=2, ensure_ascii=False) + "\n")
