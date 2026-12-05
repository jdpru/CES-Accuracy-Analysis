# Prompt: who was printed on the November ballot (web agent)

Attach `contests_to_check.csv`: 76 US general-election contests, 2006–2024. Attach nothing else.

---

For each contest in the attached file (`contest_id`, `year`, `state`, `office`, `district`), establish exactly which candidates were printed on the November general-election ballot that year. The contests were drawn from several lists. Don't assume anything is unusual about any of them, and don't guess why one is included: many are ordinary.

District numbers are the districts used in that November election. At-large is district 1. Every contest is for the November general election only. If a special election for the same seat was on the same November ballot, or the year's regular election was decided at a runoff, report it separately and say so.

## What to find for each contest
1. **Printed candidates.** Every candidate printed on the November ballot, each with:
   - the name and the party label as printed;
   - every ballot line, for fusion states;
   - the certified November votes.
2. **Not printed.** Every certified or counted write-in, separately and labelled as a write-in. A write-in with a party label is still a write-in.
3. **Withdrawn, died, disqualified or replaced.** Anyone who was a party's nominee or a qualified candidate for this seat after the filing deadline and did not stay a normal candidate through November. Give the date and the reason. Say whether the name was still printed in November, was replaced by someone (name them), or was removed and left blank.
4. **Primary.** For the Democratic and Republican primaries (or the top-two or jungle primary): date, candidates and votes. Write `uncontested`, `no candidate` or `cancelled` where that applies. Say who became each party's nominee if not through the primary, for example a convention or a committee replacement.
5. **Party with nobody printed.** If the Democrats or the Republicans had no candidate printed, say so directly, with the source showing it.

## Sources
- **Best:** state or county sample ballots, the certified candidate list, the official canvass or statement of vote, or the state election office's results. Archived copies are fine.
- **Next:** FEC *Federal Elections* and the Clerk of the House *Statistics of the Presidential and Congressional Election*. These print results, so they don't by themselves show that a name was printed and not written in. Say so when you rely on them.
- **Last:** Wikipedia, Ballotpedia, news stories. Use them to find documents, or for withdrawals and dates. Say so when you rely on them.
- For each contest, use at least one source that shows the ballot or the certified candidate list, or say that you could not find one.
- Read the document itself. A search-result excerpt is not a source.
- Never infer a fact that you could not find. Write `not_found`.

## Second read
A second worker, who has not seen the first answers, independently looks up every contest again from a different source where one exists. Reconcile each disagreement against the official document. Report the agreement rate, and list every contest on which the two first disagreed.

## Output (CSV, UTF-8)
1. **`ballot_candidates.csv`**, one row per candidate. Columns:
   - `contest_id`, `year`, `state`, `office`, `district`;
   - `candidate`, `party_as_printed`, `printed_on_ballot` (yes/no/not_found), `write_in` (yes/no);
   - `votes`;
   - `source_url`, `source_detail` (page or section), `source_type` (sample_ballot, certified_list, canvass, state_results, fec, clerk, wikipedia, ballotpedia, news).
2. **`contest_summary.csv`**, one row per contest (76 rows). Columns:
   - `contest_id`, `year`, `state`, `office`, `district`;
   - `democrats_printed`, `republicans_printed` (names, or `none`);
   - `others_printed`, `write_ins`;
   - `withdrawn_or_replaced` (name, party, date, reason, still printed or not);
   - `dem_primary`, `rep_primary` (date, candidates and votes);
   - `special_or_runoff_note`;
   - `ballot_source_found` (yes/no), `confidence` (high/medium/low), with a reason when it is not high;
   - `second_read_agrees` (yes/no), `second_read_source_url`.
3. **`README.md`**: method, agreement rate, disagreements and how each was settled, and everything not found.
4. **`failed_urls.csv`**.

Zip everything as `web_ballot_check.zip`.
