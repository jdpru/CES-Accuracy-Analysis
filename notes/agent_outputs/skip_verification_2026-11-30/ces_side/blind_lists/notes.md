# Blind list check: notes
Run order: 00_meta.R, 01_extract.R, 02_tab.R, 04_lists.R, 05_returns.R, 06_match.R, 07*.R (eyeball prints), 08_prepost.R, 09_cross.R, 10_final.R, 12_2008file.R, 13_write.R, 14_misc.R (run.sh sets the R environment).
Outputs: lists.csv (all contests), mismatches.csv, counts.csv, borderline_name_matches.csv, pre_post_list_differences.csv, generic_party_items_without_a_party.csv, nonmajor_candidates_8pct_plus_not_offered.csv.
House returns file read: MD5 93f4ebd45c4f7e5f848044384b6ae6a3 (file is modified and uncommitted in this worktree).

## Conventions
- Units: post state x post district (2006 v1002/v1003; 2008 V259/V264; 2010 V206_post/V276_post; 2012 cdid113_post; 2014 cdid_post; 2016 cdid115_post; 2018/2020 cdid116_post; 2022 cdid118_post; 2024 cdid119_post). Noncitizens (code 2) dropped. 2006 post = v4001 complete, or incomplete with a post answer.
- Names: _post variables (AG/SoS 2018+ are post only). AG/SoS 2006, 2010-2016 are generic D/R/Other items with no names; 2008 has no AG/SoS item.
- Post-wave early voters were asked the post item again in every year from 2012, so the post item is used.
- Returns: lines summed within candidate string; misc/scatter rows and 0-vote rows are not candidates. Texas 2006 House districts 15,21,23,25,28 exist only as special rows in our file. Territories dropped; DC kept.
- D/R write-ins below 5% or beside a named same-party candidate count as only_write_in_difference. mismatch_type is the most serious type; all_types_auto is the machine's full list before by-eye overrides.
- Party label: 2008/2010 slots 1 and 2 have a fixed D/R label in the item; others use the party variable.
- 2008/2006 name variables are the embedded names; whether names appeared on the 2006 or 2008 screen cannot be read from the data file. 2006 released House codes: 1 D, 2 R, 3 did not vote in race, 4 did not vote, 5 not sure, 6 third, 7 fourth, 8 fifth party (8 never used; 7 only VA-6). Code 2 never occurs in the 46 units with only a Democrat named, code 1 never in the 11 with only a Republican (one stray in DC).
- 2008: the House vote item was not asked in 59 units (mostly districts without both a D and an R).
- The separate 2008 election file differs from the in-data names: it lacks LA-2 and LA-4, gives IA-5 as Rob Hubler and adds William Russell in PA-12, drops most third-party names, and has Adam Goodman where the data have Jack Kevorkian (MI-9).
- Within-unit list differences: HI-2 2006 (Hanabusa 24 / Hirono 15); HI-1 2006 only a text-encoding difference; blanks: OK governor 2014 (310 of 404 blank, 210 of them with a vote code), single respondents in WA governor 2008, ME Senate 2012, OH-8 and OH Senate 2024.
- Five units where a blank-list respondent has a vote code: NC Senate 2012 (1), VA Senate 2016 (1), TX Senate 2022 (1), DC 2006 (2).
- Pre vs post: no post list disagrees in substance with the pre list except OH-14/MD-1 2012 etc. (a handful of pre-wave respondents), GA governor 2010 pre (Handel, 184), and MN Senate special 2018 (Karin/Karen).
- 2022 CA and 2024 CA have one CES item but two seats with the same candidates; IL 2010 likewise.
