suppressPackageStartupMessages({library(dplyr); library(readxl); library(openxlsx); library(lubridate); library(stringr)})
setwd("/Users/jdpruett/Repos/CES Accuracy Analysis/.claude/worktrees/2024-ces-data-validation-d84163")
source("code/utilities/election_return_utilities.R"); source("code/utilities/accuracy_utilities.R")
returns_dir <- "data/Benchmarks/Election Returns"
read_returns <- function(files, ...) {
  parts <- lapply(file.path(returns_dir, files), read_excel, ...)
  for (p in parts[-1]) if (!identical(names(p), names(parts[[1]]))) stop("Column mismatch")
  bind_rows(parts)
}
raw <- read_returns(c("State_Legislative_and_Constitutional_Offices_2006_2023.xlsx", "State_Legislative_and_Constitutional_Offices_2024.xlsx"), guess_max = 20000) %>% mutate(year = year(election_date))
cat("rows by year 2022/2024:", sum(raw$year==2022), sum(raw$year==2024), "\n")
sp <- read_excel("data/misc./mixed_in_special_election_candidates.xlsx")
SL <- raw %>% anti_join(sp, by = c("office_district","candidate","year")) %>% select(-year)
skip <- read.xlsx("data/misc./skip_conditions_final.xlsx"); cnp <- read_excel("data/misc./cross_nominee_party.xlsx")
offs <- c("State Senate"="ST_SENATOR_PARTY_rc","State House"="ST_REP_PARTY_rc","Attorney General"="AG_PARTY_rc","Secretary of State"="SECSTATE_PARTY_rc")
res <- list()
for (o in names(offs)) {
  r <- tryCatch({x <- make_bp_prop_table(SL %>% filter(office==o), offs[[o]], skip, cnp); res[[o]] <- x; "ok"}, error=function(e) conditionMessage(e))
  cat(o, ":", r, "\n")
}
# 2024 rule table
for (o in c("State House","State Senate")) {
  d <- SL %>% filter(office==o) %>% mutate(Year=format(as.Date(as.POSIXct(election_date,tz="UTC")),"%Y"), State=toupper(state),
     Party_Simplified=case_when(party_simplified=="Democrat"~"Democrat",party_simplified=="Republican"~"Republican",TRUE~"Other"))
  po <- tolower(as.character(d$party_original)); d$.dr <- !is.na(po) & grepl("dem",po) & grepl("rep",po)
  d <- d %>% group_by(Year,State,office_district,district,candidate) %>% mutate(.cross=(any(Party_Simplified=="Democrat")&any(Party_Simplified=="Republican"))|any(.dr)) %>% ungroup()
  print(as.data.frame(cross_nominee_rule_table(d) %>% filter(Year=="2024") %>% mutate(share=round(100*cross_share,2), margin=round(100*dr_margin,2)) %>% select(State,n_cross,share,margin,excluded)))
}
p <- bind_rows(res, .id="office") %>% filter(Year=="2024", Party_Simplified %in% c("DEM","REP")) %>% select(office, State, Party_Simplified, Proportion) %>% tidyr::pivot_wider(names_from=Party_Simplified, values_from=Proportion)
options(width=200); print(as.data.frame(p %>% mutate(across(c(DEM,REP), ~round(100*.x,2)))), row.names=FALSE)
