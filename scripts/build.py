"""Build data/iban-formats.csv (one row per country) and data/iban-lengths.csv (countries per IBAN length, SWIFT
registry only) from schwifty's IBAN registry, merging the overwrite file into the generated one as schwifty does.

    python3 scripts/build.py
"""
import collections, csv, json, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
# Corrections to schwifty's registry, checked against the EPC SEPA country list and SWIFT's published formats:
# French Pacific territories inherit France's SEPA flag in schwifty but are outside SEPA; Niger's IBAN spec omits
# the 2!a at the start of its BBAN (2!a22!n), so the spec would give 24 characters instead of 28; Mayotte uses France's
# format, but schwifty gives it no branch code or check digits and runs the account number over them.
NOT_SEPA = {"NC", "PF", "WF", "TF"}
SPEC_FIX = {"NE": "NE2!n2!a22!n"}
POSITIONS_FROM = {"YT": "FR"}
NAME_FIX = {"BA": "Bosnia and Herzegovina", "CG": "Republic of the Congo", "CD": "DR Congo"}
POS = {"bank_code": "bank_code_position", "branch_code": "branch_code_position", "account_code": "account_number_position",
       "national_checksum_digits": "national_check_digits_position"}


def merge(left, right):
    out = dict(left)
    for k, v in right.items():
        out[k] = merge(left[k], v) if isinstance(left.get(k), dict) and isinstance(v, dict) else v
    return out


def main():
    gen = json.loads((ROOT / "archive" / "schwifty-iban-generated.json").read_text())
    over = json.loads((ROOT / "archive" / "schwifty-iban-overwrite.json").read_text())
    reg = {k: merge(gen.get(k, {}), over.get(k, {})) for k in sorted(set(gen) | set(over))}
    for cc in NOT_SEPA:
        reg[cc]["in_sepa_zone"] = False
    for cc, spec in SPEC_FIX.items():
        reg[cc]["iban_spec"] = spec
    for cc, parent in POSITIONS_FROM.items():
        reg[cc]["positions"] = reg[parent]["positions"]
    names = {r["ISO3166-1-Alpha-2"]: r["CLDR display name"] or r["official_name_en"]
             for r in csv.DictReader(open(ROOT / "archive" / "country-codes.csv", encoding="utf-8-sig")) if r["ISO3166-1-Alpha-2"]}
    names.setdefault("XK", "Kosovo")  # user-assigned code, not in ISO 3166-1
    names["GB"] = "United Kingdom"  # CLDR short name is "UK"
    names.update(NAME_FIX)
    names = {k: v.replace(" & ", " and ") for k, v in names.items()}
    rows = []
    for cc, v in reg.items():
        # territories may use their parent's prefix (Åland Islands IBANs start FI)
        if v["iban_length"] != v["bban_length"] + 4 or v["iban_spec"][2:5] != "2!n":
            raise SystemExit(f"inconsistent spec for {cc}: {v}")
        if cc not in names:
            raise SystemExit(f"no country name for {cc}")
        row = {"country_code": cc, "country": names[cc], "iban_prefix": v["iban_spec"][:2], "iban_length": v["iban_length"], "bban_length": v["bban_length"],
               "iban_format": v["iban_spec"], "bban_format": v["bban_spec"], "in_swift_registry": "false" if v.get("aspirational") else "true",
               "in_sepa_zone": "true" if v.get("in_sepa_zone") else "false"}
        pos = v.get("positions", {})
        for k, col in POS.items():
            # schwifty gives 0-based [start, end) offsets in the BBAN; written here as 1-based character ranges
            row[col] = f"{pos[k][0] + 1}-{pos[k][1]}" if k in pos and pos[k][1] > pos[k][0] else ""
        rows.append(row)
    (ROOT / "data").mkdir(exist_ok=True)
    with open(ROOT / "data" / "iban-formats.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    c = collections.Counter(r["iban_length"] for r in rows if r["in_swift_registry"] == "true")
    with open(ROOT / "data" / "iban-lengths.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["iban_length", "countries"])
        for n in range(min(c), max(c) + 1):
            w.writerow([n, c.get(n, 0)])
    print(len(rows), "countries;", sum(c.values()), "in the SWIFT registry")


if __name__ == "__main__":
    main()
