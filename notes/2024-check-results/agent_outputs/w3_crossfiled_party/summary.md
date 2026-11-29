# w3_crossfiled_party: own party of D+R cross-filed legislative candidates

Outputs: own_party.csv (152 rows: 134 q5 rows + 18 in 2024), by_chamber.csv, hits.csv. Script: SCRATCH/scripts/w3_crossfiled_party/build.py.

Sources: VT Legislature roster JSON/member pages (the 2007-08 roster is not online, so 2006 rows use the 2009-10 roster plus the order of labels in the VT elections DB); the VT elections DB (electionarchive.vermont.gov); NH Dept of State Manual results via the NHPR elections DB (the party in adjacent single-label general elections); the OR Legislature OData API; CT SoS election history; SC SEC ENR; palegis.us; WA SoS results. NY uses Wikipedia (secondary), because the NY Assembly and Senate sites do not show a member's own party.

coded_correctly: yes 93, no 41, unclear 3 (Felder 2016, CO write-ins x2), n/a (not yet coded, 2024) 15.

Miscoded chamber-years: VT 2020 Senate (Nitka, Mazza; 3.13 pt; not skipped), VT 2022 Senate (Sears; 2.27 pt; not skipped), VT 2020 House (L. Sullivan; 0.47 pt; not skipped), NH 2006 House (36 coded Other; 6.98%; skipped), SC 2012 Senate (SD26 Setzler/Vaughters misnamed as Tom Young; 0.89 pt; skipped). The modal party does not change in any VT case.

Not checked: own party for the CO 2010 write-in ticket (no record found). NH 2006 rests on a single single-label general for Stohl, Winchell, Garrity, Guthrie, Wells and Buxton. No observed content contained instructions.
