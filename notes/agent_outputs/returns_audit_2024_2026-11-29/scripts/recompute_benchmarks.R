# Recompute the 2024-affected state-legislative, AG and SoS benchmarks the way analysisHQ.Rmd does (make_bp_prop_table,
# which also runs check_cross_nominee_rule()), once with the backed-up 2024 file and once with the corrected one,
# and write both prop tables plus the federal/governor contest shares for comparison.
# usage: Rscript recompute_benchmarks.R <repo> <backup_dir_name> <out_dir>
args <- commandArgs(TRUE); repo <- args[1]; bak <- args[2]; outd <- args[3]
suppressPackageStartupMessages({library(dplyr); library(readxl); library(openxlsx); library(lubridate); library(stringr); library(tidyr)})
setwd(repo)
source("code/utilities/election_return_utilities.R"); source("code/utilities/accuracy_utilities.R")
returns_dir <- "data/Benchmarks/Election Returns"
skip_conditions <- read.xlsx("data/misc./skip_conditions_final.xlsx")
cross_nominee_party <- read_excel("data/misc./cross_nominee_party.xlsx")
sp <- read_excel("data/misc./mixed_in_special_election_candidates.xlsx")
run <- function(f2024, tag) {
  parts <- lapply(c(file.path(returns_dir, "State_Legislative_and_Constitutional_Offices_2006_2023.xlsx"), f2024), read_excel, guess_max = 20000)
  stopifnot(identical(names(parts[[1]]), names(parts[[2]])))
  SL <- bind_rows(parts) %>% mutate(year = year(election_date)) %>%
    anti_join(sp, by = c("state", "office_district", "candidate", "year")) %>% select(-year)
  res <- list()
  for (o in list(c("State House", "ST_REP_PARTY_rc"), c("State Senate", "ST_SENATOR_PARTY_rc"),
                 c("Attorney General", "AG_PARTY_rc"), c("Secretary of State", "SECSTATE_PARTY_rc"))) {
    msg <- NULL
    t <- withCallingHandlers(make_bp_prop_table(SL %>% filter(office == o[1]), o[2], skip_conditions, cross_nominee_party),
                             warning = function(w) { msg <<- c(msg, conditionMessage(w)); invokeRestart("muffleWarning") })
    cat(tag, o[1], "cross-nominee check:", if (is.null(msg)) "no warnings" else paste(msg, collapse = " | "), "\n")
    res[[o[1]]] <- t %>% mutate(office = o[1])
  }
  bind_rows(res) %>% mutate(version = tag)
}
before <- run(file.path(returns_dir, bak, "State_Legislative_and_Constitutional_Offices_2024.xlsx"), "before")
after  <- run(file.path(returns_dir, "State_Legislative_and_Constitutional_Offices_2024.xlsx"), "after")
write.csv(bind_rows(before, after), file.path(outd, "benchmark_recompute_sl.csv"), row.names = FALSE)
cat("written\n")
