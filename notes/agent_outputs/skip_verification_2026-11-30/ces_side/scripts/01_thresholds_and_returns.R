# Task 3: every data-based threshold, through the analysis's own code path.
# Run from the repo root. Reads only; writes to the work directory given as arg 1.
# Usage: LANG=en_US.UTF-8 LC_ALL=en_US.UTF-8 RENV_PATHS_LIBRARY=<main checkout>/renv/library \
#        Rscript notes/.../scripts/01_thresholds_and_returns.R <work_dir>
suppressPackageStartupMessages({
  library(dplyr); library(tidyr); library(readxl); library(stringr)
  library(lubridate); library(openxlsx); library(glue); library(tibble)
})
work <- commandArgs(trailingOnly = TRUE)[1]
dir.create(work, showWarnings = FALSE, recursive = TRUE)
`%notin%` <- Negate(`%in%`)
source("code/utilities/recoding_utilities.R")       # normalize_cd()
source("code/utilities/election_return_utilities.R")
# should_skip_race() only; accuracy_utilities.R defines functions and runs nothing.
source("code/utilities/accuracy_utilities.R")

# The "Election Returns" and "Misc." chunks of analysisHQ.Rmd are evaluated from the
# Rmd itself, so this is the analysis's code and not a copy of it.
rmd <- readLines("code/analysisHQ.Rmd", encoding = "UTF-8")
chunk_after <- function(marker) {
  i <- which(rmd == marker); stopifnot(length(i) == 1)
  a <- i + which(grepl("^```\\{r", rmd[(i + 1):length(rmd)]))[1]
  b <- a + which(rmd[(a + 1):length(rmd)] == "```")[1]
  rmd[(a + 1):(b - 1)]
}
eval(parse(text = chunk_after("## Election Returns")), envir = globalenv())
skip_conditions     <- read.xlsx("data/misc./skip_conditions_final.xlsx")
names(skip_conditions) <- gsub("^Skip.*$", "Skip?", names(skip_conditions))
cross_nominee_party <- read_excel("data/misc./cross_nominee_party.xlsx")

# make_bp_prop_table() builds .cross internally and hands it to check_cross_nominee_rule().
# Capture exactly the data frame it hands over, then call the analysis's rule table on it.
captured <- list()
check_cross_nominee_rule_orig <- check_cross_nominee_rule
check_cross_nominee_rule <- function(df, race_col, skip_conditions, cross_nominee_party = NULL) {
  captured[[race_col]] <<- df
  check_cross_nominee_rule_orig(df, race_col, skip_conditions, cross_nominee_party)
}
offices <- list(
  ST_SENATOR_PARTY_rc = State_senate_full, ST_REP_PARTY_rc = State_house_full,
  AG_PARTY_rc = Attorney_general_full, SECSTATE_PARTY_rc = Secretary_of_state_full
)
check <- list(); props <- list()
for (rc in names(offices)) {
  r <- try(make_bp_prop_table(offices[[rc]], rc, skip_conditions, cross_nominee_party), silent = TRUE)
  check[[rc]] <- tibble(race_col = rc, passes = !inherits(r, "try-error"),
                        message = if (inherits(r, "try-error")) as.character(r) else "")
  if (!inherits(r, "try-error")) props[[rc]] <- mutate(r, race_col = rc)
}
write.csv(bind_rows(check), file.path(work, "check_cross_nominee_rule.csv"), row.names = FALSE)
write.csv(bind_rows(props), file.path(work, "prop_tables.csv"), row.names = FALSE)

rule <- bind_rows(lapply(names(captured), function(rc)
  cross_nominee_rule_table(captured[[rc]]) %>% mutate(race_col = rc)))
write.csv(rule, file.path(work, "cross_rule_table.csv"), row.names = FALSE)

cross_rows <- bind_rows(lapply(names(captured), function(rc)
  captured[[rc]] %>% filter(.cross) %>% mutate(race_col = rc) %>%
    select(race_col, State, Year, office_district, district, candidate, party_original,
           party_simplified, votes)))
write.csv(cross_rows, file.path(work, "cross_rows.csv"), row.names = FALSE)

# Denominator check: are the chamber-wide write-in rows in the rule table's total_votes?
wi <- bind_rows(lapply(names(captured), function(rc)
  captured[[rc]] %>% mutate(race_col = rc) %>% group_by(race_col, State, Year) %>%
    summarise(all_rows_votes = sum(votes, na.rm = TRUE),
              chamberwide_writein_votes = sum(votes[grepl("^All districts \\(write-in", office_district)], na.rm = TRUE),
              other_writein_votes = sum(votes[party_simplified %in% "Write-In" & !grepl("^All districts \\(write-in", office_district)], na.rm = TRUE),
              dem = sum(votes[PrimaryParty == "Democrat"], na.rm = TRUE),
              rep = sum(votes[PrimaryParty == "Republican"], na.rm = TRUE),
              oth = sum(votes[PrimaryParty == "Other"], na.rm = TRUE),
              .groups = "drop")))
write.csv(wi, file.path(work, "chamber_totals.csv"), row.names = FALSE)

# Returns exactly as the analysis uses them, plus the raw file with a removal flag
raw <- State_legislative_0623_raw %>%
  mutate(.row = row_number())
kept <- raw %>% anti_join(special_candidates_to_remove, by = c("state", "office_district", "candidate", "year"))
raw$removed_by_special_list <- !(raw$.row %in% kept$.row)
write.csv(raw, file.path(work, "returns_state.csv"), row.names = FALSE)
write.csv(Governor_0622, file.path(work, "returns_gov.csv"), row.names = FALSE)
write.csv(Senate_0622, file.path(work, "returns_sen_used.csv"), row.names = FALSE)
write.csv(read_returns(c("US_Senate_Returns_2006_2022.xlsx", "US_Senate_Returns_2024.xlsx")), file.path(work, "returns_sen_raw.csv"), row.names = FALSE)
write.csv(House_0622, file.path(work, "returns_house.csv"), row.names = FALSE)
cat(nrow(raw), "state rows;", sum(raw$removed_by_special_list), "removed;",
    nrow(special_candidates_to_remove), "list rows\n")
print(bind_rows(check))
