# Recovery ledger

## Statewide official nominee totals

| State and office | D | R | Other nominated | All nominated | Candidate lines |
|---|---:|---:|---:|---:|---:|
| Arkansas 2006 State House | 137,133 | 120,809 | 6,616 | 264,558 | 63 |
| South Dakota 2006 State Senate | 127,775 | 167,042 | 10,125 | 304,942 | 69 |

## Rules applied

- Only named official nominees in the November 7, 2006 general-election chamber pages are summed.
- D and R are separate; C and I are Other.
- Arkansas House District 97 has 51 write-in votes for **Sid Sargent**, listed separately in the scan and excluded from nominee totals. No SD Senate write-in candidate line is on the included pages.
- SD Senate Districts 3 and 12 print a separate RECOUNT block repeating the same candidate totals. Each candidate is counted once.

## Page and scope verification

- Arkansas official scan: `Arkansas2006_PP__GE_Election_Results.pdf`, PDF pp. 65-71. This is bounded by State Senate on PDF p. 64 and State Treasurer on PDF p. 72. It supplies 32 contested House districts / 63 nominee lines.
- South Dakota official scan: `SD2006G.pdf`. State Senate district ranges appear in nonsequential scanned PDF positions: p. 25 (1-8), p. 27 (9-16), p. 26 (17-24), p. 24 (25-32), and p. 22 (33-35). I checked candidate names/party labels against their vote columns and the printed total column.
- Arkansas HD87: the general-return candidate label is blank for Mark Martin. The ledger preserves that blank in `official_party_label`; `aggregation_party=R` is a separately evidenced normalization. Official evidence: Arkansas Secretary of State, *Arkansas Electoral History*, 86th General Assembly representatives, `Mark Martin (R), District 87`, https://www.sos.arkansas.gov/uploads/elections/historical_report1210.pdf. The official general-return summary on PDF p. 70 gives Martin 4,715 and Frank Dixon 2,974.

`candidate_ledger.csv` is the district-by-candidate ledger with source page references.
