"""usage: write_verdicts.py <p1 hits.csv> <e1_effects.csv> <outdir>"""
import sys, os, re, ast
import pandas as pd
h = pd.read_csv(sys.argv[1]); e1 = pd.read_csv(sys.argv[2]); out = sys.argv[3]
ST = {'DISTRICT OF COLUMBIA':'DC','HAWAII':'HI','IDAHO':'ID','MASSACHUSETTS':'MA','MAINE':'ME','NEW HAMPSHIRE':'NH','NEW YORK':'NY','VERMONT':'VT','WYOMING':'WY'}
V = []
def add(i, verdict, corrected, evidence, notes=''):
    r = h.loc[i]
    V.append(dict(source_agent='p1_4_house', hit_ref=f'hits.csv row {i} ({r.check_id} {r.state} {r.district}; {r.severity})',
                  verdict=verdict, corrected_values=corrected, evidence=evidence, notes=notes))
MEDSL = 'federal/US_house_us_district_medsl.tab'
CTSOV = 'text/returns/legislature/CT/CT_legislature_district_sos.txt'
NYSB = 'text/returns/legislature/NY/NY_legislature_district_sboe.txt'
PIPE = ('Pipeline: AHQ L1229-1281 House_0622 -> apply_candidate_name_crosswalk -> recalculate_total_votes(.,"district") '
        '(election_return_utilities.R L115-146 sums candidatevotes over EVERY row of the district) -> candidate_level_proportions '
        '(AHQ L1236-1275: groups by candidate name, Proportion = Candidate_Votes/Total_Votes). Statewide party path: '
        'recalculate_total_votes(.,"statewide") + calculate_state_level_party_proportions (L1-56: main_party by state x candidate name). '
        'No House-specific non-vote filter (drop_president_nonvotes is President only).')
# ---------------- decisions
add(15, 'PARTLY', 'severity fyi (not decision)',
    f'{MEDSL} line 33147: GREG KIDD, NO POLITICAL PARTY, 36.05%; only Kidd in NV-2. ces24.parquet NV-2 slot1 "Robert Kidd"/"Independent" (pre-wave name also "Robert Kidd"); 62 of 157 chose, weighted 25.7%. Benchmark is MARK E. AMODEI (R, 55.0%), matched by normalized name; match_candidate_fuzzy (AU L1683) is only called for the top candidate, so the Kidd match never enters the pipeline.',
    'Last-name-only match confirmed. Identity cannot be settled from the collection (no NV SoS House source). Same district, same unaffiliated label and only Kidd on the ballot make same-person likely; either way no benchmark or party-share effect (CES party Independent -> Other; returns NO POLITICAL PARTY -> OTHER).')
add(17, 'PARTLY', 'severity fyi (not decision)',
    f'{MEDSL} line 33501: AARON BASHIR, REPUBLICAN, 28.5%; only Bashir and the only R in PA-2. CES slot2 "Haroon Bashir"/"Republican" (pre-wave same); 24 of 112 chose, weighted 34.1%. Benchmark BRENDAN F. BOYLE (D) matched normalized.',
    'Identity not settleable from the collection (no PA source). Same party, sole R nominee: same person very likely ("Aaron" as an anglicized "Haroon" is a guess, outside knowledge). Not the benchmark; the statewide party path uses the returns party (REP), so no effect.')
add(139, 'CONFIRMED', 'no change; impact of the round question is small once EXHAUSTED is dropped',
    f'{MEDSL} lines 32950-32952 (2024 ME-2): THERIAULT 194,445; EXHAUSTED BALLOTS 11,340; GOLDEN 197,151; no WRITEIN row (ME-1 has BLANK 14,037 instead). Precedent in the same file, 2022 ME-2 (lines 32226-32230): GOLDEN 165,136, POLIQUIN 146,142, BOND 21,655, EXHAUSTED BALLOT 322,778. JD\'s SoS-sourced 2022 file (US_House_Returns_2006_2022.xlsx rows MAINE 2022 D2) has GOLDEN 153,074 / POLIQUIN 141,260 / BOND 21,655 (round 1). So MEDSL\'s 2022 finalists carry final-round counts while the round-1 loser keeps round-1 votes: MEDSL ME-2 RCV rows are not round 1. No Maine congressional source in SCRATCH/raw/2024_returns (only legislature/ME/ME_statehouse_district_sos.xlsx and ME_statesenate_district_sos.xlsx; NOTES.md has no ME federal entry).',
    'With only two ballot candidates, round 1 and the final round differ only by transferred write-in ballots (2022 ME-2 write-ins were 393), so once the EXHAUSTED row is dropped Golden\'s share (50.35%) should move by well under 0.1 pt. Outside knowledge (unverified): the reported final margin was about 2,700 votes, matching 197,151-194,445=2,706, i.e. these look like final-round counts. Still needs ME SoS round-1 file.')
add(142, 'CONFIRMED', 'none',
    f'{MEDSL} lines 33797-33799: one WI-8 2024 contest (WIED 240,040; LYERLY 178,666; SCATTERING 272), special=FALSE, no duplicate (state,district,candidate,party) keys anywhere in 2024. The MEDSL special flag is TRUE only in 1996 (60 rows) and 2006 (30 rows), never 2008-2024, so special=FALSE is not evidence that this is the regular race. No WI congressional source in the collection (legislature/WI has only the state house/senate WEC PDFs). CES lists Lyerly (D) and Wied (R), the candidates of both contests.',
    'Cannot tell regular from special from the files. Same two candidates, so the benchmark winner and party are the same either way; the share difference is likely small but unknown.')
# ---------------- blockers: B6
add(62, 'CONFIRMED', 'none',
    f'{MEDSL} line 33696: MARK COESTER, party "REPUBLICAN, LIBERTARIAN", fusion_ticket TRUE, 104,451. CES VT slot2 "Mark Coester"/"Republican". VT has no REP-labelled House row, so statewide REP share = 0.0% (my replica) unless party_simplified is set to REP.',
    'Agree with the other verifier assigned to VT Coester; not re-adjudicated here.')
# ---------------- E2
add(89, 'PARTLY', 'Larson 59.85% -> 63.13% (+3.29 pt); statewide CT House DEM 57.69 -> 58.85 with CT-5 also fixed (non-vote rows absent in CT)',
    f'{MEDSL} line 32663: candidate "WORKING FAMILIES", party NA, 10,861, fusion_ticket FALSE. {CTSOV} L1316-1365: CD1 columns Democratic Party John B. Larson / Republican Jim Griffin / Working Families Party John B. Larson / Green Mary L. Sanders; Total 197,788 / 115,065 / 10,861 / 6,768 (exact match to MEDSL). Replica: district total 330,482 = sum of the 4 rows; Larson 197,788/330,482 = 59.85%; credited 208,649/330,482 = 63.13%.',
    'Line, value and owner confirmed. The hits.csv evidence figures (61.88% -> 65.28%) are wrong: they drop the WF row from the denominator, which the pipeline does not do; summary.txt figures (59.85 -> 63.13) are right.')
add(91, 'PARTLY', 'Hayes 50.75% -> 53.40% (+2.65 pt)',
    f'{MEDSL} line 32680: "WORKING FAMILIES", NA, 8,931. {CTSOV} L1552-1616: CD5 columns Democratic Jahana Hayes / Republican George Logan / Working Families Party Jahana Hayes / write-ins Darwish, Ferguson; Total 171,362 / 157,267 / 8,931 / 76 / 3. Replica: 171,337/337,605 = 50.75%; credited 180,268/337,605 = 53.40%.',
    'hits.csv evidence (52.13% -> 54.85%) wrong for the same reason as CT-1; summary.txt right. Note SOV Hayes 171,362 and Logan 157,267 vs MEDSL 171,337 / 157,258 (see new_hits E18).')
add(90, 'CONFIRMED', 'Massey 39.55% -> 41.08%; statewide CT REP 40.14 -> 40.43 (+0.29 pt); benchmark DeLauro unchanged (58.88%)',
    f'{MEDSL} line 32668: "INDEPENDENT", NA, 5,018. {CTSOV} L1468-1503: CD3 Independent Party column = Michael Massey, Total 5,018.',
    'A blocker only for the statewide party share (small), not for the district benchmark.')
add(92, 'CONFIRMED', 'King 23.25% -> 25.65% as-is (24.46 -> 26.98 once BLANK dropped); statewide NY REP 42.34 -> 42.41 (+0.07 pt); benchmark Meeks unchanged',
    f'{MEDSL} line 33256: candidate "CONSERVATIVE", party "COMMON SENSE", fusion_ticket TRUE, 5,840. {NYSB} L491-501 (PDF page 16 of 255, not 15): "Paul King (REP) 56,689 ... 62,529" and "Paul King (CON, CS) 5,840".',
    'The SBOE page is 16 (the "Page 15 of 255" footer closes the previous page). Effect is small. The full scan of 2024 House rows finds no other party-only or blank-name line: the only ones are CT lines 32663, 32668, 32680 and NY line 33256. Generic rows (WRITEIN, SCATTERING, ALL OTHERS, OTHER WRITE-INS, MISCELLANEOUS) are rule 7 vote rows. No fusion name variants (minor-line name differing from the major-line name) exist in 2024.')
# ---------------- E1 (all 46)
for i, r in h[h.check_id == 'E1'].iterrows():
    st = ST[r.state]; cd = int(r.district)
    m = re.search(r"\{.*\}", r.evidence); claimed = ast.literal_eval(m.group(0))
    mine = e1[(e1.st == st) & (e1.cd == cd)].iloc[0]
    mine_d = {p.split('=')[0]: int(p.split('=')[1]) for p in mine.nonvote.split('; ')}
    lines = re.search(r"rows \[([^\]]*)\]", r.evidence).group(1)
    ok = (claimed == mine_d) and (lines.replace(' ', '') == str(mine.lines).strip('[]').replace(' ', ''))
    add(i, 'CONFIRMED' if ok else 'PARTLY',
        f'benchmark {mine.top}: {mine.share_with}% with the rows vs {mine.share_without}% without ({mine.delta:+.2f} pt)',
        f'{MEDSL} lines {mine.lines}: {mine.nonvote} (strings and amounts {"match" if ok else "DIFFER from"} hits.csv). {PIPE}',
        'Conditional blocker: these rows land in the denominator only if the 2024 House file is appended from MEDSL as-is. MEDSL 2016-2022 carries the same row types (e.g., 2022 MA BLANKS x9, NY BLANK x26 / VOID x14, HI, IA, VT, WY) and JD\'s US_House_Returns_2006_2022.xlsx has none, so the earlier build dropped them; the R code has no guard. ' +
        ('MA-3..MA-7 are uncontested: the benchmark drops ~15-27 pt. ' if st == 'MA' and cd in (3,4,5,6,7) else '') +
        ('Overlaps E10 (row 139). ' if st == 'ME' and cd == 2 else ''))
# ---------------- fyi sample
add(0, 'CONFIRMED', 'counts 192/465/112/581/237 are all post-wave respondents; analysis sample (immstat!=2) gives AL 191, GA 456, LA 111, NC 574, NY 236',
    'ces24.parquet: cdid118_post != cdid119_post only for inputstate_post 1, 13, 22, 36, 37. OH-8: 127 respondents see (Vanessa Enoch, Warren Davidson), 1 sees no names.', '')
for i, cd_extra in [(1, 'CRITTER MILTON, UNITY PARTY, 4,084 (1.2%), line 32618'), (2, 'ADAM WITHROW, UNITY PARTY, 2,721 (0.7%)'), (3, 'SUSAN PATRICIA HALL, UNITY PARTY, 3,677 (1.1%)')]:
    add(i, 'PARTLY', 'reclassify B3 -> B2 (CES shows a different Unity name than the Unity candidate on the ballot); action unchanged (keep as Other, rule 15)',
        f'{MEDSL}: the district has a real Unity candidate not offered by the CES: {cd_extra}. ' + ('text/returns/legislature/CO/CO_legislature_district_sos.txt L7219-7223: "State Senator - District 18 ... Judy Amabile (DEM) / Gary Swing (UNI)", so the CES CO-3 name is the SD-18 Unity candidate.' if i == 2 else 'CES Unity name not found anywhere in the collection.'),
        'Not an off-ballot extra: the ballot had a Unity candidate under another name. 0-1 respondents chose the slot; no benchmark effect.')
add(10, 'PARTLY', 'possible B2 (wrong name for the Independent slot) rather than B3; action unchanged',
    f'{MEDSL} ME-1: ETHAN WELD ALCORN, UNENROLLED INDEPENDENT, 20,883 (4.9%) is on the ballot and not offered; CES slot3 is "Elias Bassile"/"Independent" (1 chose).',
    'Could be a withdrawn candidate replaced by Alcorn; cannot tell from the files.')
add(12, 'PARTLY', 'possible B2 rather than B3; action unchanged',
    f'{MEDSL} OR-5: BRETT SMITH, INDEPENDENT, 18,665 (4.7%) not offered; CES slot3 "Andrew Aasen"/"Independent" (4 chose, 3.2% weighted).', 'As ME-1.')
for i in (4, 7, 13):
    add(i, 'CONFIRMED', 'none', f'{MEDSL}: no candidate with the CES name or party label in the district (e.g., GA-1 only Carter R / Hewitt D; IA-1 Bohannan / Miller-Meeks / WRITEIN; PA-1 Ehasz / Fitzpatrick).', 'Consistent with an off-ballot extra (rule 15).')
add(51, 'CONFIRMED', 'none', f'{MEDSL}: CA-20 VINCE FONG 65.1%, MIKE BOUDREAUX (REP) 34.9%; CES offers only Vince Fong.', '')
add(56, 'CONFIRMED', 'none', f'{MEDSL}: MA-1 MILLERON 133,552 / (385,005 - BLANKS 26,947) = 37.3%; CES offers only Richard Neal.', 'Share as stated uses the blank-excluded denominator.')
add(58, 'CONFIRMED', 'none', f'{MEDSL}: NC-6 MCDOWELL 69.2%, KEVIN E. HAYES (CONSTITUTION) 30.8%; CES offers only Addison McDowell.', '')
add(85, 'CONFIRMED', 'none', f'{MEDSL} line 32681 JOHN J. WHALEN III vs CES "John Whallen"; my Jaro (p=0) 0.157 in the party pool, picks Whallen correctly. Benchmark is McBride (exact).', '')
add(87, 'CONFIRMED', 'none', f'{MEDSL} line 32925 ROSS SHALES (R, 2.3%) vs CES "Ross Shale".', '')
add(88, 'CONFIRMED', 'none', f'{MEDSL} line 33052 MIKE SALIBA (LIBERTARIAN, 1.3%) vs CES "Mike Salibo".', '')
add(76, 'CONFIRMED', 'none', 'Recomputed Jaro 0.5063 (MA-2 Shea -> "Other"). Wrong person, but match_candidate_fuzzy is only called for the benchmark (AU L535), so harmless.', '')
add(79, 'CONFIRMED', 'none', 'Recomputed Jaro 0.4381 (CA-20 Boudreaux -> Vince Fong, party pool). Harmless for the same reason.', '')
add(140, 'CONFIRMED', 'none', f'{MEDSL} lines 32472-32476 equal text/returns/legislature/AK/AK_stateleg_district_sos.txt L36-48 (Begich 159,550; Hafner 3,417; Howe 13,010; Peltola 152,828; Write-in 750; Total 329,555).', 'MEDSL = summary first-preference. The RCV report (official_reports/e76.txt, Round 1) shows slightly different counts; see new_hits.')
add(141, 'CONFIRMED', 'none', f'{MEDSL} lines 33630-33633: TX-18 TURNER 151,834, CENTONZE 66,810, write-ins 14 and 62; no other TX-18 contest. CES TX-18 lists Sylvester Turner (D) and Lana Centonze (R), the regular-race nominees.', 'The unexpired-term special is not in the file (no other TX-18 rows), so it is excluded as rule 12 requires.')
add(154, 'CONFIRMED', 'none', f'{MEDSL} line 32736: FL-20 SHEILA CHERFILUS-MCCORMICK 1 vote, totalvotes -1 (placeholder); line 33465 OK-3 LUCAS 1, -1.', '')
add(168, 'CONFIRMED', 'none', f'{MEDSL} line 33613: TX-9 AL GREEN 184,141 = totalvotes.', '')
add(29, 'CONFIRMED', 'none', f'{MEDSL} MA-3: ALL OTHERS 6,861 / (362,678 - 91,119) = 2.53%.', '')
add(144, 'CONFIRMED', 'none', f'{MEDSL}: CA-12 SIMON and TRAN both DEMOCRAT; both offered.', '')
pd.DataFrame(V).to_csv(os.path.join(out, 'verdicts.csv'), index=False)
print(pd.DataFrame(V).verdict.value_counts())
