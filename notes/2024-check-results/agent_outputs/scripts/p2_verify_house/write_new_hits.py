import sys, os, pandas as pd
out = sys.argv[1]
M = 'federal/US_house_us_district_medsl.tab'; CT = 'text/returns/legislature/CT/CT_legislature_district_sos.txt'
rows = [
 dict(check_id='B2', year=2024, state='COLORADO', office='US House', district='1;3;8', candidates='Dom Waters / Gary Swing / Dan Ward (CES, Unity) vs CRITTER MILTON / ADAM WITHROW / SUSAN PATRICIA HALL (returns, UNITY PARTY)',
      evidence=f'{M}: CO-1 CRITTER MILTON UNITY PARTY 4,084 (1.2%, line 32618); CO-3 ADAM WITHROW UNITY PARTY 2,721 (0.7%); CO-8 SUSAN PATRICIA HALL UNITY PARTY 3,677 (1.1%); none offered by the CES. CES slot3 shows Dom Waters / Gary Swing / Dan Ward (Unity); 0, 1 and 1 respondents chose them. {CT.replace("CT/CT_legislature_district_sos","CO/CO_legislature_district_sos")} L7219-7223: Gary Swing (UNI) is the State Senate District 18 candidate. p1_4_house filed these as B3 off-ballot extras.',
      severity='fyi', rule_applied='rule 15 (keep respondents as Other)', decision_needed='', proposed_action='none (disclose): describe as wrong Unity names shown for a real Unity slot, not extra candidates'),
 dict(check_id='B2', year=2024, state='MAINE; OREGON', office='US House', district='ME-1; OR-5', candidates='Elias Bassile vs ETHAN WELD ALCORN; Andrew Aasen vs BRETT SMITH',
      evidence=f'{M}: ME-1 ETHAN WELD ALCORN UNENROLLED INDEPENDENT 20,883 (4.9%); OR-5 BRETT SMITH INDEPENDENT 18,665 (4.7%); neither offered. CES slot3 shows "Elias Bassile"/"Independent" (1 chose) and "Andrew Aasen"/"Independent" (4 chose, 3.2% weighted).',
      severity='fyi', rule_applied='rule 15', decision_needed='', proposed_action='none (disclose); possibly withdrawn candidates replaced on the ballot'),
 dict(check_id='E18', year=2024, state='CONNECTICUT', office='US House', district='2;3;5', candidates='JOE COURTNEY; MIKE FRANCE; JEFFERY RUSSELL; LEO ALMONEY; JAHANA HAYES; GEORGE LOGAN',
      evidence=f'{CT} L1467 (CD2 Total): Courtney 218,294, France 157,963, Russell (write-in) 5, Kusmierski 3 vs {M} 218,162 / 157,878 / 4 / 3. L1616 (CD5 Total): Hayes 171,362, Logan 157,267 vs MEDSL 171,337 / 157,258. CD3 header lists write-in Leo Almoney (total 0), absent from MEDSL. CD1, CD3 and CD4 candidate totals match exactly.',
      severity='fyi', rule_applied='', decision_needed='', proposed_action='none: share differences < 0.02 pt; optionally take CT House totals from the SOV when building the 2024 file'),
 dict(check_id='E9', year=2024, state='NEW YORK; MARYLAND', office='US House', district='NY-4; MD-1', candidates='ANTHONY D’ESPOSITO; JOSHUA W. O’BRIEN',
      evidence=f'{M} lines 33248, 33251, 32955 use a curly apostrophe (U+2019); CES uses a straight one ("Anthony D\'Esposito", "Joshua O\'Brien"), so the case-insensitive exact match fails and Jaro is used.',
      severity='fyi', rule_applied='rule 19', decision_needed='', proposed_action='none (neither is the benchmark); optionally normalize U+2019 to \' when building the 2024 file'),
 dict(check_id='E10', year=2024, state='ALASKA', office='US House', district='AL', candidates='NICK BEGICH; MARY SATTLER PELTOLA; JOHN WAYNE HOWE; ERIC HAFNER',
      evidence=f'{M} lines 32472-32476 equal the Election Summary Report (text/returns/legislature/AK/AK_stateleg_district_sos.txt L36-48: Begich 159,550; Peltola 152,828; Howe 13,010; Hafner 3,417; write-in 750). The RCV Detailed Report Round 1 (text/returns/legislature/AK/official_reports/e76.txt p.2) gives Begich 159,777; Peltola 152,948; Howe 13,210; Hafner 3,558; Blanks 5,788; Overvotes 572 (no write-in line). Begich share 48.41% (summary, write-ins in denominator) vs 48.49% (RCV round 1).',
      severity='fyi', rule_applied='rule 13', decision_needed='', proposed_action='none: keep the summary first-preference counts MEDSL uses (difference 0.08 pt); note the two first-round sources differ'),
 dict(check_id='E10', year=2022, state='MAINE', office='US House', district='2', candidates='JARED F. GOLDEN; BRUCE POLIQUIN; TIFFANY BOND',
      evidence=f'{M} lines 32226-32230 (2022 ME-2): GOLDEN 165,136, POLIQUIN 146,142, BOND 21,655, EXHAUSTED BALLOT 322,778, WRITEIN 393. JD\'s US_House_Returns_2006_2022.xlsx (ME 2022 D2, source maine.gov) has GOLDEN 153,074, POLIQUIN 141,260, BOND 21,655: round 1. So MEDSL ME-2 RCV contests mix final-round finalist counts with the eliminated candidate\'s round-1 count.',
      severity='fyi', rule_applied='rule 13', decision_needed='', proposed_action='none for 2022 (already fixed); evidence that 2024 MEDSL ME-2 is probably final-round, so take ME-2 2024 from the ME SoS round-1 report'),
]
pd.DataFrame(rows).to_csv(os.path.join(out, 'new_hits.csv'), index=False)
print(len(rows))
