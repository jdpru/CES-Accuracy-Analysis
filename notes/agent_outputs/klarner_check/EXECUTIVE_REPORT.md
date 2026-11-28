# Executive report

## Outcome
All803 supplied rows have a comparison record:127 exceed requested thresholds,660 are below them, and16 have no Klarner benchmark. Of127 flags,121 are used in the paper. New Jersey2018 House is the sole used-in-paper row lacking a benchmark.

Input and original Klarner files were not edited. The package preserves the originally delivered audit tables and adds reproducible derived data.

## Largest baseline gaps
Ranked by threshold-relative severity (see methods):
1. Illinois 2014 State Senate: D 7.641628pp; R -7.641628pp; total 263.792492%; attribution ours-likely.
2. Illinois 2014 State House: D 12.593955pp; R -12.843166pp; total 246.364510%; attribution ours-likely.
3. Vermont 2018 State Senate: D 7.556194pp; R -8.060935pp; total 129.378921%; attribution Klarner-confirmed/mixed.
4. Ohio 2010 State Senate: D 38.996039pp; R -39.603282pp; total -82.216591%; attribution ours-likely.
5. New Hampshire 2022 State Senate: D -0.058453pp; R -0.063554pp; total 100.244314%; attribution Klarner-confirmed.
6. Indiana 2006 State Senate: D -28.706322pp; R 30.372417pp; total -50.771959%; attribution ours-likely.
7. Colorado 2010 State Senate: D -28.258325pp; R 27.978886pp; total -47.356143%; attribution ours-likely.
8. Alaska 2012 State Senate: D -1.800860pp; R -2.181824pp; total 61.408405%; attribution ours-likely.
9. New Hampshire 2022 State House: D 0.360036pp; R -0.476190pp; total 51.651119%; attribution Klarner-confirmed.
10. South Carolina 2008 State House: D -1.388027pp; R 1.391470pp; total -50.000000%; attribution ours-likely.
11. South Carolina 2008 State Senate: D 0.067552pp; R -0.065881pp; total -50.000000%; attribution ours-likely.
12. Vermont 2012 State Senate: D 14.538861pp; R -7.478621pp; total 0.000000%; attribution coding-convention/mixed.
13. Utah 2006 State Senate: D 12.583586pp; R -11.716986pp; total 28.426409%; attribution Klarner-confirmed.
14. Vermont 2012 State House: D 10.842262pp; R -8.357818pp; total 0.000000%; attribution coding-convention/mixed.
15. New Hampshire 2010 State House: D 1.445751pp; R -1.769892pp; total 32.188325%; attribution ours-likely/mixed.

The full ranked list is audit/flagged_state_years_ranked.csv. Full row explanations and examples are in reports/FLAGGED_ROW_REPORTS.md and the original audit CSV.

## Previously corrected targets
Oklahoma2008 House STILL FLAGS: input720949 versus official/Klarner841190, a120241 shortfall; benchmark-minus-input +16.678156%. Official totals D359146/R476008/O6036 and58 vote-reporting districts match Klarner.43 further blank-vote roster records are official unopposed seats.
All other listed corrected targets pass thresholds but are not necessarily identical. Notable residuals: CT2016 House D-0.244222pp/R+0.231403pp/total-0.446677%; SC2012 House D-0.230608pp/R-0.457134pp/total+0.800040%; Idaho2006 Senate D+0.064400pp/R+0.108668pp/total-0.171870%. Exact values are in the tables.

## Oregon2016 House, baseline gap only
Using Klarner's own codes: D885226, R758732, O118330, total1762288; D50.231631%, R43.053803%. Versus input: D+3.741631pp, R-1.176197pp, total+2.568389%.
The separately packaged Oregon audit reconstructs official cross-nominations and has DIFFERENT party totals. This is intentional scope separation, not a competing calculation of the same coded benchmark.

## Connecticut House district3,2016
The complete official roster contains Minnie Gonzalez, Democratic,4454 votes only. No additional party line, candidate or write-in entry is listed. Your supplied roster entry is complete. See the dedicated report.

## What remains blocked
The statewide input contains no district/candidate records. Missing-district, duplicate-contest and party-transfer arithmetic often suggests a cause but cannot establish actual input district values. Obtain the underlying extraction to finish those diagnoses. Reports explicitly distinguish verified official evidence from hypotheses.
