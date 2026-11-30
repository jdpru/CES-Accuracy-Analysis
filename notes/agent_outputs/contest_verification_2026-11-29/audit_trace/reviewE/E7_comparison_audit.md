# E7 independent second read: New York Assembly, 3 November 2020

**46 of 46 primary records agree:** 37 candidate-party lines and 9 `Scattering` rows. No missing, extra, duplicate, or disagreeing candidate or write-in lines. No named write-ins are printed on these nine district tables. `Blank` and `Void` are reconciliation rows, not missing candidates; `Total Votes by County` is the printed inclusive total, not a vote line.

[Original NYS Board of Elections PDF](https://results.elections.ny.gov/document/128). I first extracted the district tables directly from the supplied original PDF and saved the separate 73-row source transcription, including each county column and the printed candidate totals, before reading `groupE/results.csv`. I checked the PDF table layout, that each row sums across all counties to `Total Votes by Party`, that the party lines sum to each printed `Total Votes by Candidate`, and that each county column sums to its footer. I compared the frozen district figures, exact candidate names, party abbreviations, `Scattering`, inclusive totals and PDF pages to the primary records. No primary file was changed. Pages below are both printed and one-based PDF pages.

| AD | PDF p. | Matched rows | Named party lines + Scattering = excluding Blank/Void | Excluding + Blank + Void = inclusive | County footer sum = inclusive |
|---:|---:|---:|---|---|---|
| 9 | [127](https://results.elections.ny.gov/document/128#page=127) | 7 | 69,365 + 20 = 69,385 | 69,385 + 6,071 + 28 = 75,484 | 32,901 + 42,583 = 75,484 |
| 64 | [182](https://results.elections.ny.gov/document/128#page=182) | 5 | 52,327 + 57 = 52,384 | 52,384 + 2,899 + 6 = 55,289 | 11,962 + 43,327 = 55,289 |
| 98 | [216](https://results.elections.ny.gov/document/128#page=216) | 4 | 41,502 + 541 = 42,043 | 42,043 + 19,330 + 51 = 61,424 | 48,966 + 12,458 = 61,424 |
| 110 | [228](https://results.elections.ny.gov/document/128#page=228) | 6 | 68,668 + 95 = 68,763 | 68,763 + 3,085 + 31 = 71,879 | 46,497 + 25,382 = 71,879 |
| 115 | [233](https://results.elections.ny.gov/document/128#page=233) | 4 | 43,090 + 236 = 43,326 | 43,326 + 12,856 + 6 = 56,188 | 34,335 + 19,347 + 2,506 = 56,188 |
| 116 | [234](https://results.elections.ny.gov/document/128#page=234) | 5 | 52,626 + 19 = 52,645 | 52,645 + 1,994 + 23 = 54,662 | 26,930 + 27,732 = 54,662 |
| 119 | [237](https://results.elections.ny.gov/document/128#page=237) | 5 | 47,834 + 20 = 47,854 | 47,854 + 3,059 + 12 = 50,925 | 3,760 + 47,165 = 50,925 |
| 124 | [242](https://results.elections.ny.gov/document/128#page=242) | 5 | 59,029 + 11 = 59,040 | 59,040 + 3,604 + 12 = 62,656 | 25,133 + 2,827 + 34,696 = 62,656 |
| 139 | [257](https://results.elections.ny.gov/document/128#page=257) | 5 | 52,640 + 92 = 52,732 | 52,732 + 10,772 + 36 = 63,540 | 29,431 + 17,881 + 16,228 = 63,540 |
| **All nine** | | **46** | **487,081 + 1,091 = 488,172** | **488,172 + 63,670 + 205 = 552,047** | |

**Files.** `E7_independent_source_rows.csv` preserves every source row in printed order, the two or three contributing geographies, each county’s figure, and the district figure. `E7_row_comparison.csv` gives one agreement per primary record (CSV row numbers count the header as row 1). Its county-sum expression follows the named column order in the source transcription.

**SHA-256.** Original PDF: `2a46f54c1b2a32be9f7352ffd9162d55f012ea051ce03b30ef8978d9fea69ea7`; frozen source transcription: `dd3f4c799314363d5a084e7cb2df3b6292368ef94b0c3705f88cc146b9a39a31`; primary CSV as read: `5c2e4305bafa840d5b2b98f7293b97af44e439516ebd153918c82845e6230594`.
