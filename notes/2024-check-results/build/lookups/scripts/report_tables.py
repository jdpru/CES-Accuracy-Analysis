"""Emit markdown tables (rows added, checks) for REPORT.md from the build outputs."""
import csv
import subprocess

B = ("/private/tmp/claude-501/-Users-jdpruett-Repos-CES-Accuracy-Analysis--claude-worktrees-"
     "2024-ces-data-validation-d84163/65f05fb8-58b6-4a58-9b90-b4e337bcb08c/scratchpad/build/lookups")
REPO = "/Users/jdpruett/Repos/CES Accuracy Analysis/.claude/worktrees/2024-ces-data-validation-d84163"


def md(rows, header):
    out = ["| " + " | ".join(header) + " |", "|" + "---|" * len(header)]
    for r in rows:
        out.append("| " + " | ".join(str(x).replace("|", "\\|").replace("\n", " ") for x in r) + " |")
    return "\n".join(out)


parts = {}
diff = subprocess.run(["git", "-C", REPO, "diff", "-U0", "--", "data/misc./ces_weighting_stage_variables.csv"],
                      capture_output=True, text=True).stdout
parts["stage"] = "\n".join(l for l in diff.splitlines() if l.startswith(("@@", "+2024")))

rows = list(csv.DictReader(open(f"{B}/skip_rows_added.csv", encoding="utf-8")))
reasons = []
for r in rows:
    if r["Reason"] not in reasons:
        reasons.append(r["Reason"])
parts["skip"] = md([(r["excel_row"], r["State"], r["Year"], r["Race"], r["Skip?"], f"R{reasons.index(r['Reason']) + 1}")
                    for r in rows], ["Excel row", "State", "Year", "Race", "Skip?", "Reason"])
parts["reasons"] = "\n".join(f"- R{i + 1}: `{x}`" for i, x in enumerate(reasons))

chk = list(csv.DictReader(open(f"{B}/codebook24_codelist_check.csv", encoding="utf-8")))
parts["codes"] = md([(c["row"], c["mother"], c["variable"], c["codes"], c["codes_in_data"],
                      c["unlisted_codes_in_data"] or "none") for c in chk],
                    ["Sheet row", "Mother variable", "Variable.name", "Code list", "Codes in 2024 data", "Unlisted"])

vep = list(csv.DictReader(open(f"{B}/diffs/VEP_changes.csv", encoding="utf-8")))
parts["vep"] = md([(v["sheet"], v["cell"], v["before"], v["after"][:120] + ("..." if len(v["after"]) > 120 else ""))
                   for v in vep if "AG" not in v["cell"] or "AG2" == v["cell"]], ["Sheet", "Cell", "Before", "After"])

for k, v in parts.items():
    open(f"{B}/_part_{k}.md", "w", encoding="utf-8").write(v + "\n")
print("ok")
