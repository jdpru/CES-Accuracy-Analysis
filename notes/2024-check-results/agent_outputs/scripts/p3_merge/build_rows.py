import sys, os, re, shutil
import pandas as pd
S = sys.argv[1]
OUT = os.path.join(S, 'out'); PR = os.path.join(OUT, 'p3_merge', 'proposed_rows')
os.makedirs(PR, exist_ok=True)

# 1. skip rows
sk = pd.read_csv(os.path.join(OUT, 'p2_verify_coverage', 'skip_rows_2024_corrected.csv'), dtype=str).fillna('')
sk['issue_id'] = ''
sk.loc[(sk.State == 'NEBRASKA') & sk.Race.str.startswith('ST_SENATOR'), 'issue_id'] = 'B-20'
sk.loc[(sk.State == 'NEW YORK') & sk.Race.str.startswith('ST_SENATOR'), 'issue_id'] = 'B-21'
m = (sk.State == 'NEW YORK') & sk.Race.str.startswith('ST_REP')
sk.loc[m, 'issue_id'] = 'B-22; D-01'
sk.loc[m, 'tier'] = 'required if D-01 = whole-vote reading (1.080 pt); drop if line-split reading (0.41 pt)'
sk.loc[(sk.State == 'VERMONT'), 'issue_id'] = 'B-23'
sk.loc[sk.issue_id == '', 'issue_id'] = 'A-03'
cond = []
hl = {'CANDIDATE': "Conditional formatting, not a static fill: C (Race) contains 'CANDIDATE' -> light aqua (accent5 tint 0.6, dxfId 1)",
      'PARTY': "Conditional formatting, not a static fill: C (Race) contains 'PARTY' -> light orange (accent6 tint 0.6, dxfId 0)"}
for race in ['ST_REP', 'ST_SENATOR']:
    for kind in ['CANDIDATE', 'PARTY']:
        cond.append(dict(State='OKLAHOMA', Year='2024', Race=f'{race}_{kind}_rc', **{'Skip?': 'True'},
                         Reason='Votes are reported for fewer than half of the seats up (uncontested seats canceled)',
                         highlighting=hl[kind], tier='conditional: only if D-03 = skip (recommendation is keep); reason wording is new and needs JD',
                         ces24_substantive_n='', note='House 32 of 101 seats with votes; Senate 11 of 24', pipeline_needs_row='', issue_id='D-03'))
for kind in ['CANDIDATE', 'PARTY']:
    cond.append(dict(State='PENNSYLVANIA', Year='2024', Race=f'ST_REP_{kind}_rc', **{'Skip?': 'True'},
                     Reason='Audit sheet shows at least one candidate with both Democratic and Republican party-line votes.',
                     highlighting=hl[kind], tier='conditional: only if L-04 keeps the "any D+R -> skip" precedent (rule 10 alone keeps PA: 0.495 pt)',
                     ces24_substantive_n='', note='HD32 McAndrew "Democratic / Republican" 31,207 votes', pipeline_needs_row='', issue_id='L-04; D-02'))
sk = pd.concat([sk, pd.DataFrame(cond)], ignore_index=True)
order = ['State', 'Year', 'Race', 'Skip?', 'Reason', 'tier', 'issue_id', 'pipeline_needs_row', 'ces24_substantive_n', 'note', 'highlighting']
sk[order].to_csv(os.path.join(PR, 'skip_rows_2024.csv'), index=False)

# 2. overrides and modal exceptions
ov = pd.DataFrame([
    dict(table='candidate_benchmark_overrides (AU ~L1444)', Year=2024, State='MAINE', Office_or_Variable='US Senate', District='statewide', Candidate_or_Category='DEMI KOUZOUNAS',
         R_line='2024, "MAINE", "US Senate", "statewide", "DEMI KOUZOUNAS",', issue_id='B-08', note='Name after fix_suffix_position + format_reverse of "KOUZOUNAS, DEMI" (run in R). CES shows "Demitroula Kouzounas" (R-only pool, Jaro 0.183): hand-review the match.'),
    dict(table='candidate_benchmark_overrides (AU ~L1444)', Year=2024, State='VERMONT', Office_or_Variable='US Senate', District='statewide', Candidate_or_Category='GERALD MALLOY',
         R_line='2024, "VERMONT", "US Senate", "statewide", "GERALD MALLOY",', issue_id='B-08', note='Exact match to CES "Gerald Malloy".'),
    dict(table='modal_exceptions (AU L1073)', Year=2024, State='MAINE', Office_or_Variable='U.S. Senate', District='', Candidate_or_Category='Republican',
         R_line='2024, "MAINE", "U.S. Senate", "Republican",', issue_id='B-08', note='Pairs with the override (same party).'),
    dict(table='modal_exceptions (AU L1073)', Year=2024, State='VERMONT', Office_or_Variable='U.S. Senate', District='', Candidate_or_Category='Republican',
         R_line='2024, "VERMONT", "U.S. Senate", "Republican",', issue_id='B-08', note='Pairs with the override (same party).'),
])
ov.to_csv(os.path.join(PR, 'overrides_and_modal_exceptions_2024.csv'), index=False)

# 3. stage CSV
st = pd.read_csv(os.path.join(OUT, 'p1_2_guide', 'ces_weighting_stage_variables_2024_draft.csv'), dtype=str)
m = st.Variable == 'Residence Duration'
st.loc[m, 'Notes'] = 'No corresponding variable is named at any stage of the 2024 guide (pp. 14-17). The residence-duration item is in the 2024 file as CC24_368 (Residency; guide2024.txt:2358-2360).'
st.to_csv(os.path.join(PR, 'ces_weighting_stage_variables_2024.csv'), index=False)

# 4. codebook rows
shutil.copy(os.path.join(OUT, 'p1_1_vars', 'codebook24_vote_rows_draft.csv'), os.path.join(PR, 'codebook24_vote_rows.csv'))

# 5. governor cand_num
gv = pd.DataFrame([
    (6, 'INDIANA', 'Rainwater, Donald', 'LIBERTARIAN', 'Donald Rainwater (Libertarian)'),
    (10, 'MISSOURI', 'Slantz, Bill', 'LIBERTARIAN', 'Bill Slantz (Libertarian)'),
    (15, 'MONTANA', 'Leib, Kaiser', 'LIBERTARIAN', 'Kaiser Leib (Libertarian)'),
    (22, 'NORTH CAROLINA', 'Ross, Mike', 'LIBERTARIAN', 'Mike Ross (Libertarian)'),
    (27, 'NORTH DAKOTA', 'Coachman, Michael', 'INDEPENDENT', 'Michael Coachman (Independent)'),
    (47, 'WEST VIRGINIA', 'Kolenich, Erika Klie', 'LIBERTARIAN', 'Erika Kolenich (Libertarian)'),
], columns=['excel_row', 'state', 'candidate', 'party_detailed', 'ces_GovCand3_post'])
gv['file'] = '~/Downloads/Governor_Returns_2024.xlsx'; gv['field'] = 'cand_num'; gv['old'] = 'NA'; gv['new'] = 3
gv['issue_id'] = 'A-01'; gv['note'] = 'Cosmetic: OTHER totals unchanged. UT: no third CES candidate, Lyman stays NA.'
gv.to_csv(os.path.join(PR, 'governor_cand_num_2024.csv'), index=False)

# 6. returns fixes
rows = []
def R(file, ref, state, district, candidate, field, old, new, action, rule, issue, tier='required', note=''):
    rows.append(dict(file=file, record_or_line=ref, state=state, district=district, candidate=candidate, field=field,
                     old=old, new=new, action=action, rule=rule, issue_id=issue, tier=tier, note=note))
PF = 'federal/US_president_state_medsl.csv (record number, header = 1; physical line = record + 1 after record 4318)'
R(PF, 'all 2024 rows', '(all)', 'nationwide', '(all)', 'party_simplified', 'DEMOCRAT / REPUBLICAN / LIBERTARIAN / NA', 'DEM / REP / OTHER / OTHER', 'recode', 'rule 11', 'B-09', note='Recode party_simplified, not party_detailed; assert no NA.')
R(PF, '4294', 'ALABAMA', 'nationwide', 'WRITE-IN', 'party_simplified', 'NA', 'OTHER', 'set', 'rule 7', 'B-09', note='8,738 votes')
R(PF, '4744', 'VERMONT', 'nationwide', 'SPOILED', '(row)', '268', '', 'drop', 'rule 7', 'B-10')
R(PF, '4639', 'NEW YORK', 'nationwide', 'SCATTERING', '(row)', '100', '', 'drop', 'rule 7', 'B-12', note='Double-counts five itemized write-ins (100).')
R(PF, '4694', 'RHODE ISLAND', 'nationwide', 'WELLS, ROBERT', 'candidatevotes', '59', '359', 'set', 'rule 7', 'B-11', note='RI Summary Results Report p.2 and FEC both 359.')
R(PF, 'all 2024 rows', '(all)', '', '', 'district', '(missing)', 'nationwide', 'add column', 'inventory section 4', 'B-13')
R(PF, '4318', 'CALIFORNIA', 'nationwide', 'PETER\\r\\nSONSKI', 'candidate', 'PETER\\r\\nSONSKI', 'PETER SONSKI', 'clean', 'rule 19', 'F-08', tier='optional')
R('federal/US_president_state_fec.xlsx -> President file', 'FEC row 40', 'PENNSYLVANIA', 'nationwide', 'WRITE-INS (SCATTERED)', '(new row)', '', '24526', 'add row (writein TRUE, OTHER)', 'rule 7', 'D-08', tier='if D-08 = yes')
R('federal/US_president_state_fec.xlsx -> President file', 'FEC row 4', 'ARIZONA', 'nationwide', 'Ayyadurai 77; De la Cruz 689; Skousen 53; scattered 23', '(new rows)', '', '842', 'add rows (writein TRUE, OTHER)', 'rule 7', 'D-08', tier='if D-08 = yes')
R('federal/US_president_state_fec.xlsx -> President file', 'FEC MT rows', 'MONTANA', 'nationwide', 'Ayyadurai 21; scattered 6', '(new rows)', '', '27', 'add rows (writein TRUE, OTHER)', 'rule 7', 'D-08', tier='if D-08 = yes')
R('~/Downloads/US_Senate_Returns_2024.xlsx', '(new row)', 'PENNSYLVANIA', 'statewide', 'SCATTERED', '(new row)', '', '(from FEC 2024 Senate results; not in collection)', 'add row', 'rule 7', 'D-08', tier='if D-08 = yes; needs input')
HF = 'federal/US_house_us_district_medsl.tab (line number, header = 1)'
h = pd.read_csv(os.path.join(OUT, 'p1_6_fedreturns', 'hits.csv'), dtype=str).fillna('')
h['r'] = range(1, len(h) + 1)
for _, x in h[(h.check_id == 'E1') & (h.severity == 'blocker') & (h.office == 'US House')].iterrows():
    ln = re.search(r'tab:row (\d+)', x.evidence).group(1); v = re.search(r'=(\d+) ', x.evidence).group(1)
    iss = 'B-18' if 'EXHAUSTED' in x.candidates else 'B-15'
    R(HF, ln, x.state, x.district, x.candidates, '(row)', v, '', 'drop (whole-string match)', 'rule 7', iss)
R(HF, '32950-32952', 'MAINE', '2', 'GOLDEN; THERIAULT', 'candidatevotes', 'probably final-round', 'Maine SoS round-1 counts incl. write-ins', 'replace', 'rule 13', 'B-18', tier='required; needs input')
for ln, st_, d, old, new, v, src in [
    ('32663', 'CONNECTICUT', '1', 'WORKING FAMILIES', 'JOHN B. LARSON', '10,861', 'CT SOV CD1'),
    ('32668', 'CONNECTICUT', '3', 'INDEPENDENT', 'MICHAEL MASSEY', '5,018', 'CT SOV CD3'),
    ('32680', 'CONNECTICUT', '5', 'WORKING FAMILIES', 'JAHANA HAYES', '8,931', 'CT SOV CD5'),
    ('33256', 'NEW YORK', '5', 'CONSERVATIVE', 'PAUL KING', '5,840', 'NY SBOE p.16 "Paul King (CON, CS) 5,840"')]:
    R(HF, ln, st_, d, old, 'candidate', old, new, 'set (keep the party line as its own row)', 'rule 9', 'B-17', note=f'{v} votes; {src}. Use the exact string of the candidate\'s major-line row.')
R(HF, 'all 2024 rows', '(all)', '', '', 'party_simplified (new)', '(missing)', 'DEMOCRAT, DEMOCRATIC-FARMER-LABOR, DEMOCRATIC-NONPARTISAN LEAGUE -> DEM; REPUBLICAN, "REPUBLICAN, LIBERTARIAN" -> REP; write-ins and all else -> OTHER', 'create from party (rename party -> party_detailed)', 'rules 9, 11', 'B-16')
R(HF, '33696', 'VERMONT', '0', 'MARK COESTER', 'party_simplified', '(OTHER under exact map)', 'REP', 'set', 'rules 9, 11', 'B-16', note='party "REPUBLICAN, LIBERTARIAN", 104,451; CES label Republican; party_source manual')
for ln, d, c in [('33068', '1', 'RACHEL BOHMAN'), ('33074', '3', 'KELLY MORRISON'), ('33083', '6', 'JEANNE HENDRICKS'), ('33086', '7', 'A J "JOHN" PETERS'), ('33089', '8', 'JEN SCHULTZ')]:
    R(HF, ln, 'MINNESOTA', d, c, 'party_simplified', '(OTHER under exact map)', 'DEM', 'set', 'rule 11', 'B-16', note='party DEMOCRATIC-FARMER-LABOR; CES label Democratic')
R(HF, '33420', 'NORTH DAKOTA', '0', 'TRYGVE HAMMER', 'party_simplified', '(OTHER under exact map)', 'DEM', 'set', 'rule 11', 'B-16', note='party DEMOCRATIC-NONPARTISAN LEAGUE; CES label Democratic')
R(HF, '32480', 'ARIZONA', '2', 'DAVID ALEXANDER (write-in)', 'party_simplified', 'DEM under a party map', 'OTHER', 'set', 'rule 11', 'B-16', note='write-in tagged DEMOCRAT, 22 votes')
R(HF, '32617', 'COLORADO', '1', 'CHARLES H. "CHUCK" NORRIS (write-in)', 'party_simplified', 'DEM under a party map', 'OTHER', 'set', 'rule 11', 'B-16', note='write-in tagged DEMOCRAT, 88 votes')
pd.DataFrame(rows).to_csv(os.path.join(PR, 'returns_fixes_2024.csv'), index=False)

# 7. CES_Reported_Errors rows
pd.DataFrame([('2024', 'President', '2.05'), ('2024', 'U.S. Senate', '1.97'), ('2024', 'Governor', '3.06'),
              ('2024', 'Attorney General', '3.67'), ('2024', 'Secretary of State', '3.15')],
             columns=['Year', 'Race', 'RMSE']).assign(source='2024 guide p.18 Table 3 (Root MSE, vvweight_post, validated voters)', issue_id='A-02'
             ).to_csv(os.path.join(PR, 'ces_reported_errors_2024.csv'), index=False)

# 8. pre-2024 rows (handled separately)
pre = []
vt = {'ST_REP': {'2006': 6.33, '2008': 1.09, '2014': 1.19, '2020': 6.73, '2022': 6.28},
      'ST_SENATOR': {'2006': 4.49, '2008': 4.36, '2014': 4.53, '2020': 6.65, '2022': 4.97}}
RW = ('Party-level benchmark ambiguous: candidates whose official label names a major party without being simply that party '
      '(candidates cross-filed as both Democratic and Republican) received enough votes that assigning them to the Democratic '
      'or Republican Party could change the compared party or move its share by at least 1 point.')
for race, yrs in vt.items():
    for y, p in yrs.items():
        for kind in ['CANDIDATE', 'PARTY']:
            pre.append(dict(file='skip_conditions_final.xlsx', State='VERMONT', Year=y, Race=f'{race}_{kind}_rc', value='TRUE', Reason=RW, issue_id='L-01', note=f'D+R share {p} pt'))
for race, p in {'ST_REP': 5.96, 'ST_SENATOR': 4.73}.items():
    for kind in ['CANDIDATE', 'PARTY']:
        pre.append(dict(file='skip_conditions_final.xlsx', State='OREGON', Year='2022', Race=f'{race}_{kind}_rc', value='TRUE', Reason=RW, issue_id='L-02', note=f'D+R share {p} pt'))
pre.append(dict(file='accuracy_utilities.R modal_exceptions', State='CONNECTICUT', Year='2006', Race='U.S. Senate', value='Democrat', Reason='2006, "CONNECTICUT", "U.S. Senate", "Democrat",', issue_id='L-05', note='only if JD says yes'))
pre.append(dict(file='accuracy_utilities.R modal_exceptions', State='VERMONT', Year='2006', Race='U.S. Senate', value='Republican', Reason='2006, "VERMONT", "U.S. Senate", "Republican",', issue_id='L-05', note='only if JD says yes'))
pre.append(dict(file='mixed_in_special_election_candidates.xlsx row 91', State='MASSACHUSETTS', Year='2022', Race='office_district', value='Massachusetts State Senate 1st Suffolk and Middlesex District', Reason='drop " (Historical)"', issue_id='L-06', note='+0.024 pt D share'))
pre.append(dict(file='Governor_Returns_2006_2022.xlsx row 242', State='NEW MEXICO', Year='2018', Race='party_simplified', value='OTHER', Reason='was "OtHER"', issue_id='L-11', note='0 votes'))
pre.append(dict(file='skip_conditions_final.xlsx', State='OKLAHOMA', Year='2008', Race='ST_SENATOR_*_rc', value='TRUE', Reason='reword to "Data is not available" (unverified)', issue_id='L-09', note=''))
pd.DataFrame(pre).to_csv(os.path.join(PR, 'pre2024_candidate_rows.csv'), index=False)

# 9. code and lookup edits
E = []
def C(target, where, change, issue, kind='required'):
    E.append(dict(target=target, location=where, change=change, issue_id=issue, tier=kind))
C('analysisHQ.Rmd', 'L471-475 ces_citizenship_var', 'add "24" = "immstat"', 'B-05')
C('analysisHQ.Rmd', 'L412-423 CES_24_subset_vars; L45-56 CES_24_raw read', 'add the 73-name 2024 list (p1_1 summary); read the 2024 .dta', 'B-04')
C('data_structures.R', 'L1-39 pre_post_location_vars', 'add "2024" = list(pre_state = "inputstate", post_state = "inputstate_post")', 'B-06')
C('analysisHQ.Rmd', 'L1704-1713 yearly_ces_wt_vars', 'add "2024" = c("commonpostweight","anesrake_weight_full","anesrake_weight_restricted")', 'B-06')
C('analysisHQ.Rmd', 'L626-750 CDID / age / region / POST_STATE / clean_NAs blocks', 'add 2024; CDID_post_rc = normalize_cd(cdid119_post)', 'B-06')
C('analysisHQ.Rmd', 'L533-545, L578-581, L622, L1511, L1553-1561, L1643, L1682-1692', 'add 2024 to update_list_all_years, update_ces_rc_datasets, year_mapping, run_weighting, add_weights_to_df, discrepancy years', 'B-06')
C('analysisHQ.Rmd', 'L255, L352, L509 CPS loops', 'seq(2006, 2024, 2) and cps_sample_2024 (needs the CPS 2024 extract)', 'B-06; N-03')
C('analysisHQ.Rmd', 'L126 Senate file read', 'read a Senate file that includes the 2024 xlsx rows (append to US_Senate_Returns_2006_2022.xlsx or rename to 2006_2024)', 'B-14')
C('analysisHQ.Rmd', 'President file read', 'read President_Returns_2008_2024 with the rebuilt 2024 rows; keep 2008/2012 MA/NY rows verbatim (stopifnot nrow == 4)', 'B-13')
C('election_return_utilities.R', 'president_nonvote_rows and leftover regex', 'add "SPOILED"; add SPOIL to the regex', 'B-10')
C('election_return_utilities.R / analysisHQ.Rmd', 'House and Senate paths (recalculate_total_votes)', 'optional guard: stop if any whole-string non-vote candidate remains (BLANK, BLANKS, BLANK VOTES, VOID, OVER VOTES, UNDER VOTES, UNDERVOTES, OVERVOTES, SPOILED, EXHAUSTED BALLOTS)', 'B-15; B-14', 'optional')
C('accuracy_utilities.R', '~L1444 candidate_benchmark_overrides; L1073 modal_exceptions', 'add the 4 rows in overrides_and_modal_exceptions_2024.csv', 'B-08')
C('accuracy_utilities.R', 'keep_modal_only L1056-1103', 'stopifnot each modal_exceptions row matches exactly one error row and pairs with an override or the top candidate party', 'A-11', 'recommended')
C('recoding_utilities.R', 'clean_NAs character branch', 'add "__NA__" and "-1"', 'A-05', 'recommended')
C('figuresHQ.ipynb', 'cells 19, 21, 31, 33, 35, 54, 56', 'extend between(2008, 2022), range(2008, 2023, 2), paired_years/used_years, years and stage lists, sample rows to 2024; add (2024, "Target strata") to undocumented_stage_years; add 2024 to guide_only_patterns "Presidential vote, current election"; Table 5 2024 row (dates Oct. 1-Nov. 4 / Nov. 6-Dec. 10; completion rate 33.2%)', 'B-07')
C('additionalFiguresHQ.ipynb', 'cells 11, 13, 15, 17, 55, 62, 64', 'extend the year filters and lists to 2024', 'B-07')
C('CODEBOOK.xlsm', 'new sheet "24"', 'add proposed_rows/codebook24_vote_rows.csv plus the sheet-22 demographic blocks renamed CC24_', 'B-02; B-03')
C('data/misc./ces_weighting_stage_variables.csv', '19 new rows', 'insert proposed_rows/ces_weighting_stage_variables_2024.csv after each 2022 row', 'B-01')
C('data/misc./skip_conditions_final.xlsx', 'append rows', 'proposed_rows/skip_rows_2024.csv: required tier (NE, NY Senate, VT) now; NY Assembly per D-01; OK per D-03; precedent rows optional. Drop the helper columns when appending; appended rows inherit the conditional formatting', 'B-20; B-21; B-22; B-23; A-03')
C('data/misc./CES_Reported_Errors.xlsx', 'append 5 rows', 'proposed_rows/ces_reported_errors_2024.csv', 'A-02')
C('Governor_Returns_2024.xlsx', '6 rows', 'proposed_rows/governor_cand_num_2024.csv', 'A-01', 'recommended')
pd.DataFrame(E).to_csv(os.path.join(PR, 'code_and_lookup_edits_2024.csv'), index=False)
print(len(sk), len(rows), len(pre), len(E))
