IBANs run from 15 characters in Norway to 33 in Russia; 27 is the most common length, shared by France, its overseas territories, Italy and Greece among 20 places in SWIFT's registry. This dataset has the IBAN format of every country and territory that uses one: its length, its structure, where the bank, branch and account numbers sit, and whether it is in the SEPA payments zone, for validating account numbers.

## What stands out

- **From 15 to 33 characters.** Norway's IBANs are the shortest (15), Russia's the longest (33); Germany's and the UK's are 22.
- **127 places use IBANs.** 105 countries and territories are covered by SWIFT's IBAN Registry (89 entries; territories share their parent's); 22 more, mostly in west and central Africa, use IBANs outside it. 54 are in the SEPA zone.
- **Letters are common.** 65 of the 105 registry places allow letters in the national part, so an IBAN is not always digits after the country code.

## Data

- `data/iban-formats.csv`: one row per country or territory: IBAN prefix and length, IBAN and BBAN structure in SWIFT notation, SWIFT-registry and SEPA flags, and the positions of the bank code, branch code, account number and national check digits within the national part (BBAN).
- `data/iban-lengths.csv`: the number of registry countries and territories with each IBAN length.

## Caveats

- **Territories share formats.** Åland and the French overseas territories use the Finnish and French IBAN formats and prefixes; Guernsey, Jersey and the Isle of Man use the UK's.
- **The 22 outside the SWIFT registry** come from schwifty's own list; their banks issue IBANs but SWIFT does not publish them.
- **Not every field is kept.** A few formats also mark an account type or currency code within the BBAN (Bulgaria, for example); those positions are not included, and Guinea-Bissau and Iran have no positions at all. Brazil's format is looser in schwifty than in SWIFT's registry.

## Source and licence

[schwifty](https://github.com/mdomke/schwifty), a Python IBAN library whose registry files are generated from SWIFT's [IBAN Registry](https://www.swift.com/standards/data-standards/iban-international-bank-account-number) (registry last regenerated October 2026), retrieved 19 December 2026 and archived in `archive/`. SWIFT's site blocks scripted downloads, so the registry is taken from schwifty. Country names from [core/country-codes](https://datahub.io/core/country-codes).

Format specifications are facts, shared here as public domain. schwifty's files are under the MIT licence; its notice is kept in `archive/schwifty-LICENSE.txt`. Credit SWIFT (IBAN Registry) and schwifty.

Changes made here: schwifty's overwrite file merged into its generated registry as schwifty does, positions turned into 1-based character ranges, and country names added. Three corrections to schwifty: New Caledonia, French Polynesia, Wallis and Futuna and the French Southern Territories are marked outside SEPA (schwifty gives them France's flag), Niger's IBAN format is given as NE2!n2!a22!n (schwifty omits the two letters), and Mayotte has the same bank, branch, account and check-digit positions as France, whose format it uses (schwifty leaves out the branch and check digits).

## Upkeep

Living: updated monthly. A GitHub Actions workflow re-downloads schwifty's registry files on the 10th of each month, rebuilds `data/`, checks it with the DataPressr data gate and commits any change.
