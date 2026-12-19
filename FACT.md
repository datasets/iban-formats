# Fact check: iban-formats

Claims to check: the README lede, "What stands out" and caveats, the `description` and the view.

Rebuild from the archive: `python3 scripts/build.py && git diff --stat data/` (must be unchanged).

Independent checks from `archive/schwifty-iban-generated.json` merged with `schwifty-iban-overwrite.json` (deep merge, overwrite wins): 127 entries; 22 marked aspirational (outside the SWIFT registry); 105 in the registry; lengths 15 (NO) to 33 (RU); 27 has 20 entries (FR, IT, GR, MC, SM, BI, DJ, MR and 12 French territories); DE and GB 22; in_sepa_zone 58 in schwifty, 54 after marking NC, PF, WF, TF outside SEPA; 89 registry entries (prefix equals country code); 28 places with length 27 overall; 65 registry BBAN formats contain a or c.

Claims not in the data: the licence; schwifty's last registry regeneration (commit c9ab014, 25 Oct 2026).
