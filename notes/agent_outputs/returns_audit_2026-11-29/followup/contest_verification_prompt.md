# Prompt: verify flagged state legislative contests (2006–2022)

Attach `contest_verification_input.csv`. It has 136 rows covering 36 items; each row is one row from our returns file. An item with no rows in our file appears once, as "(none in our file)".

---

You are checking specific state legislative general-election contests against official results, for a research benchmark. An independent audit of our returns file flagged each contest. The standard: **we must read the official results correctly.** Use only official sources: state election offices, county canvasses and certified precinct files. Archived copies of official documents on web.archive.org are fine. Use Ballotpedia, news and Klarner only to find where an official document lives, never as the source of a number. Never infer a number or treat a blank as zero.

## Input
`contest_verification_input.csv` columns:
- `item`, `state`, `year`, `office`, `districts`, `issue`;
- our file's rows for those districts: `our_office_district`, `candidate`, `party_original`, `votes`, `special_election`.

## What to establish for each item
For every district listed in the item, give the **official November general-election result**: every candidate, the party label exactly as printed on the ballot (all party lines for fusion candidates, each line's votes listed separately), votes, and any write-in total. Also give the election date and whether the contest was a regular election or a special or unexpired-term election. Then answer the item's question:

- **S1–S7 (a special and a regular contest in the same district):** Were there two contests for the **same seat** on the same day, or contests for **two different seats** (for example, West Virginia's two-seat Senate districts, or an unexpired term for a seat different from the one up for a regular term)? Say which of our rows belong to which contest.
- **S8 (West Virginia 2016 SD3):** Same question for the two contests (Boley–VanZile and Smith–Azinger).
- **O1–O3 (Texas 2018 SD6, Missouri 2018 SD17, Tennessee 2018 SD14):** On what date was the contest in our rows held? If it was not the November general, was there also a regular November contest for the seat? If so, give its official result.
- **R1–R7 (a special held on another date, already removed from the analysis):** Was there a regular November general-election contest for this seat in this year? If yes, give its official result. It is probably missing from our file. If no, cite the document showing that the seat was not up that November.
- **E1 (Colorado 2010 House, HD7–HD9) and E1b (Senate SD1):** Give the official results for HD7, HD8, HD9 and SD1. Our HD9 holds Greg Brophy with exactly his SD1 Senate votes (34,632).
- **E2 (Idaho 2008 House LD33):** Give the official results for seats A and B. Our seat A holds the Senate LD33 candidates (Davis and Williams).
- **E3 (South Carolina 2014 House HD122–HD124):** Give the official results; our votes look shifted by one row.
- **E4 (Arizona 2018 House LD27):** Give the official count for Reginald Bolding and the other candidates. Ours is 1,000 above Klarner's figure.
- **E5 (North Carolina 2022 Senate SD14):** Give the official count for Chris Baker and his opponent.
- **E6 (Ohio 2008 House HD77, HD78):** Give the official district totals. Ours look like one county's returns only.
- **E7 (New York 2020 Assembly AD9, 64, 98, 110, 115, 116, 119, 124, 139):** Give the official results with every party line. Ours are missing candidates or lines, and some totals are far below normal.
- **E8 (Minnesota 2006 Senate SD34) and E9 (Kansas 2016 Senate SD13):** Give the official results; our file has no rows for these districts.
- **E10 (Iowa 2008 House HD15, 63, 74, 77, 93) and E11 (Missouri 2014 House HD47, 51, 149, 163):** Give the official results; candidates or whole districts are missing from ours.
- **E12–E17 (possible reversed D/R labels):** Illinois 2012 House HD97, 98, 104; Kentucky 2010 HD72; Utah 2008 HD34; Utah 2010 HD33; Iowa 2016 HD47; Maine 2006 Senate SD35. Give each candidate's printed party and votes.

## Checking your reading
- Where the document prints a contest total, check that the candidate votes plus write-ins equal it, and report any difference.
- A second worker should independently re-read every item from the source and report agreement. Resolve each disagreement by re-reading the document.
- If an official document can't be found, mark the item `not_found` and list what you tried.

## Output
1. **`contest_verification_results.csv`**, one row per official candidate line. Columns:
   - `item`, `state`, `year`, `office`, `district`, `seat_or_term` (for example "regular", "unexpired term", "Seat A");
   - `election_date`, `regular_or_special`;
   - `candidate`, `party_as_printed`, `votes`;
   - `contest_total_if_printed`;
   - `source_url`, `source_page`;
   - `second_read_agrees` (yes/no).
2. **`contest_verification_answers.csv`**, one row per item. Columns: `item`, `answer` (a short direct answer to the item's question), `our_rows_correct` (yes / no / partly), `what_is_wrong_in_ours`, `confidence` (`high` / `medium` / `low`), `note`.
3. **`README.md`**: method, sources, anything not found, and any disagreements between workers.
4. **`failed_urls.csv`** and an **`audit_trace/`** folder with the extracted text or tables behind each number.
