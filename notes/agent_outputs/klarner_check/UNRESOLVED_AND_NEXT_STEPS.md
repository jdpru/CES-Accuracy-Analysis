# Unresolved work and agent continuation plan

## Priority1: obtain district-level user data
Required columns: state, election date, chamber, district/post, candidate ID/name, party line, votes, election type and source/provenance. Keep original and corrected versions. Without these, do not supply fabricated ours= values for district examples.

## Priority2: separate three products
Maintain (a) immutable raw Klarner-code benchmark, (b) independently corrected official benchmark and (c) proposed corrections to the input. Never transfer official Oregon nomination rules into raw Klarner-code totals.

## Priority3: inspect incomplete benchmark rows
- Alabama 2020 State House: no Klarner record; eligibility and source coverage unresolved.
- Louisiana 2018 State House: no Klarner record; eligibility and source coverage unresolved.
- Mississippi 2018 State House: no Klarner record; eligibility and source coverage unresolved.
- Mississippi 2020 State House: no Klarner record; eligibility and source coverage unresolved.
- Mississippi 2020 State Senate: no Klarner record; eligibility and source coverage unresolved.
- Mississippi 2022 State House: no Klarner record; eligibility and source coverage unresolved.
- New Jersey 2018 State House: no Klarner record; eligibility and source coverage unresolved.
- New Jersey 2018 State Senate: no Klarner record; eligibility and source coverage unresolved.
- New Jersey 2020 State House: no Klarner record; eligibility and source coverage unresolved.
- New Jersey 2020 State Senate: no Klarner record; eligibility and source coverage unresolved.
- New Jersey 2022 State House: no Klarner record; eligibility and source coverage unresolved.
- New Jersey 2022 State Senate: no Klarner record; eligibility and source coverage unresolved.
- South Carolina 2022 State Senate: no Klarner record; eligibility and source coverage unresolved.
- Virginia 2018 State House: no Klarner record; eligibility and source coverage unresolved.
- Virginia 2020 State House: no Klarner record; eligibility and source coverage unresolved.
- Virginia 2022 State House: no Klarner record; eligibility and source coverage unresolved.

## Priority4: unresolved baseline attributions
- Rank3: Vermont 2018 State Senate, Klarner-confirmed/mixed. Klarner has severely overstated candidate totals, especially Chittenden:1096537 candidate votes versus official310896, explaining785641 of888414 total excess. Also apply requested D-priority fusion; source count errors dominate and must not be silently corrected in the benchmark.
- Rank12: Vermont 2012 State Senate, coding-convention/mixed. Fusion coding difference: 49721 votes belong to candidates with Klarner code b (or separate D and R lines); the requested D-priority rule assigns all to D, not caucus party (partyt). Additional residual vote/party differences may remain.
- Rank14: Vermont 2012 State House, coding-convention/mixed. Fusion coding difference: 31409 votes belong to candidates with Klarner code b (or separate D and R lines); the requested D-priority rule assigns all to D, not caucus party (partyt). Additional residual vote/party differences may remain.
- Rank15: New Hampshire 2010 State House, ours-likely/mixed. Missing-district coverage dominates: input66 districts versus Klarner103, and472598 fewer votes. Klarner b-fusion7619 and write-ins4465 are additional smaller differences, not an explanation for the full gap. Exact omitted input districts cannot be identified from statewide totals.
- Rank18: Vermont 2010 State House, coding-convention/mixed. Fusion coding difference: 24207 votes belong to candidates with Klarner code b (or separate D and R lines); the requested D-priority rule assigns all to D, not caucus party (partyt). Additional residual vote/party differences may remain.
- Rank19: Vermont 2014 State Senate, coding-convention/mixed. Fusion coding difference: 26755 votes belong to candidates with Klarner code b (or separate D and R lines); the requested D-priority rule assigns all to D, not caucus party (partyt). Additional residual vote/party differences may remain.
- Rank27: Vermont 2018 State House, coding-convention/mixed. Fusion coding difference: 16617 votes belong to candidates with Klarner code b (or separate D and R lines); the requested D-priority rule assigns all to D, not caucus party (partyt). Additional residual vote/party differences may remain.
- Rank28: Vermont 2020 State House, coding-convention/mixed. Fusion coding difference: 32125 votes belong to candidates with Klarner code b (or separate D and R lines); the requested D-priority rule assigns all to D, not caucus party (partyt). Additional residual vote/party differences may remain.
- Rank29: Pennsylvania 2016 State Senate, coding-convention/mixed. Fusion coding difference: 210066 votes belong to candidates with Klarner code b (or separate D and R lines); the requested D-priority rule assigns all to D, not caucus party (partyt). Additional residual vote/party differences may remain.
- Rank30: Alaska 2022 State Senate, unresolved. Vote-count or coverage discrepancy; statewide totals alone cannot identify the affected input districts or establish which source is wrong.
- Rank31: Alaska 2022 State House, unresolved. Vote-count or coverage discrepancy; statewide totals alone cannot identify the affected input districts or establish which source is wrong.
- Rank35: Oklahoma 2010 State House, unresolved. Vote-count or coverage discrepancy; statewide totals alone cannot identify the affected input districts or establish which source is wrong.
- Rank36: Vermont 2016 State Senate, coding-convention/mixed. Two distinct issues: requested D-priority fusion adds Benning Caledonia10908 to D versus Klarner partyt; input D equals partyt exactly. Input also has40319 more total votes (R25346 and Other14973 over partyt), which fusion cannot explain. Extra/incorrect vote counts remain unresolved.
- Rank38: Vermont 2014 State House, coding-convention/mixed. Fusion coding difference: 10061 votes belong to candidates with Klarner code b (or separate D and R lines); the requested D-priority rule assigns all to D, not caucus party (partyt). Additional residual vote/party differences may remain.
- Rank39: Vermont 2006 State House, coding-convention/mixed. Fusion coding difference: 22922 votes belong to candidates with Klarner code b (or separate D and R lines); the requested D-priority rule assigns all to D, not caucus party (partyt). Additional residual vote/party differences may remain.
- Rank42: South Dakota 2006 State Senate, unresolved. Vote-count or coverage discrepancy; statewide totals alone cannot identify the affected input districts or establish which source is wrong.
- Rank43: Alaska 2020 State House, unresolved. Vote-count or coverage discrepancy; statewide totals alone cannot identify the affected input districts or establish which source is wrong.
- Rank45: Pennsylvania 2012 State House, coding-convention/mixed. Fusion coding difference: 298285 votes belong to candidates with Klarner code b (or separate D and R lines); the requested D-priority rule assigns all to D, not caucus party (partyt). Additional residual vote/party differences may remain.
- Rank47: New Hampshire 2006 State House, ours-likely/mixed. Input district count10 resembles county aggregation rather than Klarner103 district/post contests. Total nearly agrees but Other is129862 too high and D/R too low, indicating party-label/identifier problems. Fusion b3439 alone cannot explain the gap; exact input districts unverified.
- Rank49: Tennessee 2012 State Senate, unresolved. Vote-count or coverage discrepancy; statewide totals alone cannot identify the affected input districts or establish which source is wrong.
- Rank50: Washington 2016 State House, coding-convention/mixed. Klarner classifies Independent Democratic and Independent Republican labels as nm/Other, not as D/R lines. Seven Independent Democratic candidates sum198091, exactly the input D excess. Residual R/Other transfer14249 remains to locate.
- Rank53: Massachusetts 2006 State Senate, unresolved. Vote-count or coverage discrepancy; statewide totals alone cannot identify the affected input districts or establish which source is wrong.
- Rank54: Pennsylvania 2014 State Senate, unresolved. Party-label/wrong-vote-count mismatch with D57160 excess and R46590 shortfall in input; total input excess10570. Klarner partyt yields the same D/R totals as D-priority here, so caucus-versus-fusion rule is NOT the main explanation. Input district records required.
- Rank55: Pennsylvania 2016 State House, coding-convention/mixed. Fusion coding difference: 341942 votes belong to candidates with Klarner code b (or separate D and R lines); the requested D-priority rule assigns all to D, not caucus party (partyt). Additional residual vote/party differences may remain.
- Rank57: Pennsylvania 2014 State House, coding-convention/mixed. Fusion coding difference: 101130 votes belong to candidates with Klarner code b (or separate D and R lines); the requested D-priority rule assigns all to D, not caucus party (partyt). Additional residual vote/party differences may remain.
- Rank58: New Hampshire 2014 State House, ours-likely/mixed. Missing-district coverage: input187 districts versus Klarner204, and121114 fewer votes. Fusion b9853 and write-ins2076 may contribute to share differences but do not explain the entire total gap.
- Rank60: Arkansas 2010 State House, unresolved. Vote-count or coverage discrepancy; statewide totals alone cannot identify the affected input districts or establish which source is wrong.
- Rank62: Vermont 2016 State House, coding-convention/mixed. Fusion coding difference: 14889 votes belong to candidates with Klarner code b (or separate D and R lines); the requested D-priority rule assigns all to D, not caucus party (partyt). Additional residual vote/party differences may remain.
- Rank63: Nevada 2016 State Senate, unresolved. Vote-count or coverage discrepancy; statewide totals alone cannot identify the affected input districts or establish which source is wrong.
- Rank68: Nevada 2008 State House, unresolved. Vote-count or coverage discrepancy; statewide totals alone cannot identify the affected input districts or establish which source is wrong.
- Rank69: Wisconsin 2008 State Senate, unresolved. Vote-count or coverage discrepancy; statewide totals alone cannot identify the affected input districts or establish which source is wrong.
- Rank73: South Dakota 2008 State Senate, ours-likely/mixed. Official SD9 Tom Dempster is IND5109, agreeing with Klarner nm, not Republican. This accounts for the Other gap; remaining D/R and total differences are unresolved.
- Rank81: Utah 2012 State Senate, unresolved. Vote-count or coverage discrepancy; statewide totals alone cannot identify the affected input districts or establish which source is wrong.
- Rank83: Arkansas 2006 State House, unresolved. Vote-count or coverage discrepancy; statewide totals alone cannot identify the affected input districts or establish which source is wrong.
- Rank84: Pennsylvania 2008 State House, unresolved. Vote-count or coverage discrepancy; statewide totals alone cannot identify the affected input districts or establish which source is wrong.
- Rank91: Vermont 2008 State House, coding-convention/mixed. Fusion coding difference: 6456 votes belong to candidates with Klarner code b (or separate D and R lines); the requested D-priority rule assigns all to D, not caucus party (partyt). Additional residual vote/party differences may remain.
- Rank95: Vermont 2006 State Senate, coding-convention/mixed. Fusion coding difference: 30216 votes belong to candidates with Klarner code b (or separate D and R lines); the requested D-priority rule assigns all to D, not caucus party (partyt). Additional residual vote/party differences may remain.
- Rank96: South Carolina 2012 State Senate, unresolved. Vote-count or coverage discrepancy; statewide totals alone cannot identify the affected input districts or establish which source is wrong.
- Rank98: West Virginia 2006 State Senate, unresolved. Vote-count or coverage discrepancy; statewide totals alone cannot identify the affected input districts or establish which source is wrong.
- Rank100: Vermont 2010 State Senate, coding-convention/mixed. Fusion coding difference: 26613 votes belong to candidates with Klarner code b (or separate D and R lines); the requested D-priority rule assigns all to D, not caucus party (partyt). Additional residual vote/party differences may remain.
- Rank102: Rhode Island 2016 State House, unresolved. Vote-count or coverage discrepancy; statewide totals alone cannot identify the affected input districts or establish which source is wrong.
- Rank103: Oregon 2006 State Senate, unresolved. Vote-count or coverage discrepancy; statewide totals alone cannot identify the affected input districts or establish which source is wrong.
- Rank105: Utah 2010 State Senate, unresolved. Vote-count or coverage discrepancy; statewide totals alone cannot identify the affected input districts or establish which source is wrong.
- Rank106: Idaho 2020 State House, Klarner-confirmed/mixed. Klarner has wrong candidate/contest assignments in HD2-B: nonexistent general-election Democrat Kohles20675, Okuniewicz R3598 and Luoma L817. Official has only Okuniewicz R24273 and Luoma L4803. This confirms a Klarner-side error but does not by itself explain all chamber differences.
- Rank107: Idaho 2022 State Senate, unresolved. Vote-count or coverage discrepancy; statewide totals alone cannot identify the affected input districts or establish which source is wrong.
- Rank113: West Virginia 2008 State House, unresolved. Vote-count or coverage discrepancy; statewide totals alone cannot identify the affected input districts or establish which source is wrong.
- Rank115: New Hampshire 2010 State Senate, unresolved. Vote-count or coverage discrepancy; statewide totals alone cannot identify the affected input districts or establish which source is wrong.
- Rank127: Wyoming 2010 State House, unresolved. Vote-count or coverage discrepancy; statewide totals alone cannot identify the affected input districts or establish which source is wrong.

## Priority5: implement only verified corrections in new files
Check source cases against official district returns, reconcile statewide party and all-candidate totals, test duplicate keys and election dates, then rerun strict thresholds. Retain a correction log with old/new values and source URL. Related NH2010 report may supply newer evidence for one baseline diagnosis.
