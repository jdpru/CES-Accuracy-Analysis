# Reproduce the returns side of analysisHQ.Rmd (L120-145, L983-1290) read-only,
# and run the F1 key checks against the tables the pipeline actually joins to.
args <- commandArgs(trailingOnly = TRUE)
REPO <- args[1]; OUT <- args[2]
.libPaths(c(file.path(REPO, "renv/library/macos/R-4.4/aarch64-apple-darwin20"), .libPaths()))
suppressPackageStartupMessages({library(dplyr); library(tidyr); library(readxl); library(stringr)
  library(purrr); library(lubridate); library(tibble); library(glue); library(stringi); library(readr); library(openxlsx)})
`%notin%` <- Negate(`%in%`)
setwd(REPO)
source("code/utilities/recoding_utilities.R")
source("code/utilities/election_return_utilities.R")
# accuracy_utilities: pull candidate_benchmark_overrides + validator + keep_modal_only
au <- parse("code/utilities/accuracy_utilities.R")
for (e in au) { txt <- paste(deparse(e), collapse=" ")
  if (grepl("^(candidate_benchmark_overrides|validate_candidate_benchmark_overrides|keep_modal_only|standardize_variable_names|force_benchmark_candidate|get_top_candidate) <-", txt)) eval(e, globalenv()) }

President_0820 <- read_excel("data/Benchmarks/Election Returns/President_Returns_2008_2020.xlsx")
Governor_0622 <- read_excel("data/Benchmarks/Election Returns/Governor_Returns_2006_2022.xlsx")
Senate_raw <- read_excel("data/Benchmarks/Election Returns/US_Senate_Returns_2006_2022.xlsx")
Senate_0622 <- Senate_raw %>% filter(!(concurrent_special == TRUE & special == TRUE)) %>%
  filter(!candidate %in% "BLANK") %>% select(-concurrent_special)
House_0622 <- read_excel("data/Benchmarks/Election Returns/US_House_Returns_2006_2022.xlsx", guess_max = 20000) %>%
  mutate(district = normalize_cd(district))
SL_raw <- read_excel("data/Benchmarks/Election Returns/State_Legislative_and_Constitutional_Offices_2006_2023.xlsx", guess_max = 20000) %>% mutate(year = year(election_date))
special_rm <- read_excel("data/misc./mixed_in_special_election_candidates.xlsx")

# ---- removal list: matches per row (anti_join keys office_district, candidate, year)
rm_chk <- special_rm %>% mutate(.row = row_number() + 1) %>%
  left_join(SL_raw %>% count(office_district, candidate, year, name = "n_match"), by = c("office_district","candidate","year")) %>%
  mutate(n_match = coalesce(n_match, 0L))
# near matches for dead rows
dead <- rm_chk %>% filter(n_match == 0)
near <- map_dfr(seq_len(nrow(dead)), function(i) {
  d <- dead[i,]
  cand <- SL_raw %>% filter(year == d$year, toupper(state) == toupper(d$state))
  sc <- stringdist::stringdist(tolower(paste(d$office_district, d$candidate)), tolower(paste(cand$office_district, cand$candidate)), method="jw")
  j <- order(sc)[1:3]
  tibble(.row = d$.row, rank = 1:3, near_office_district = cand$office_district[j], near_candidate = cand$candidate[j],
         near_votes = cand$votes[j], near_special = cand$special_election[j], near_date = as.character(cand$election_date[j]), jw = sc[j])
})
write_csv(rm_chk, file.path(OUT, "removal_list_matches.csv"))
write_csv(near, file.path(OUT, "removal_list_dead_near.csv"))
cat("removal rows:", nrow(rm_chk), " dead:", sum(rm_chk$n_match==0), " multi:", sum(rm_chk$n_match>1), "\n")
cat("removal dup keys:", sum(duplicated(special_rm[,c("office_district","candidate","year")])), "\n")
cat("removal ws:", sum(special_rm$candidate != trimws(special_rm$candidate) | special_rm$office_district != trimws(special_rm$office_district), na.rm=TRUE), "\n")

State_legislative_0623 <- SL_raw %>% anti_join(special_rm, by = c("office_district", "candidate", "year")) %>% select(-year)
Attorney_general_full <- State_legislative_0623 %>% filter(office == "Attorney General")
Secretary_of_state_full <- State_legislative_0623 %>% filter(office == "Secretary of State")

# ---- crosswalk (copied verbatim from AHQ via parse of the Rmd chunk)
rmd <- readLines("code/analysisHQ.Rmd")
s <- grep("^candidate_name_crosswalk <- tibble::tribble", rmd); e <- s + which(rmd[(s+1):length(rmd)] == "```")[1] - 1
eval(parse(text = rmd[s:e]))
s2 <- grep("^apply_candidate_name_crosswalk <- function", rmd); e2 <- s2 + which(rmd[(s2+1):length(rmd)] == "```")[1] - 1
eval(parse(text = rmd[s2:e2]))
s3 <- grep("^candidate_level_proportions <- function", rmd); e3 <- s3 + which(rmd[(s3+1):length(rmd)] == "```")[1] - 1
eval(parse(text = rmd[s3:e3]))

Senate_0622_clean_fixed <- recalculate_total_votes(Senate_0622, "statewide")
key_tbl <- function(df) df %>% transmute(year, state_key = toupper(as.character(state)), office_key = as.character(office),
                                         district_key = as.character(district), candidate_key = as.character(candidate))
cw_keys <- candidate_name_crosswalk %>% mutate(.i = row_number(), state_key = toupper(state), office_key = office,
                                               district_key = as.character(district), candidate_key = candidate_raw)
tgt <- bind_rows(key_tbl(Senate_0622_clean_fixed) %>% mutate(tbl="Senate_0622_clean_fixed"),
                 key_tbl(House_0622) %>% mutate(tbl="House_0622"))
cw_chk <- cw_keys %>% left_join(tgt %>% count(year, state_key, office_key, district_key, candidate_key, name="n_match"),
                                by=c("year","state_key","office_key","district_key","candidate_key")) %>% mutate(n_match=coalesce(n_match,0L))
# canonical name present? and what rows exist for the contest
cw_chk <- cw_chk %>% rowwise() %>% mutate(
  clean_present = sum(tgt$year==year & tgt$state_key==state_key & tgt$office_key==office_key & tgt$district_key==district_key & tgt$candidate_key==candidate_clean),
  contest_rows = paste(unique(tgt$candidate_key[tgt$year==year & tgt$state_key==state_key & tgt$office_key==office_key & tgt$district_key==district_key]), collapse=" | ")) %>% ungroup()
# also where the raw row sits in the unfiltered Senate file
cw_chk <- cw_chk %>% rowwise() %>% mutate(in_raw_senate = sum(Senate_raw$year==year & toupper(Senate_raw$state)==state_key & Senate_raw$candidate==candidate_key)) %>% ungroup()
write_csv(cw_chk %>% select(-state, -office, -district), file.path(OUT, "crosswalk_matches.csv"))
print(cw_chk %>% select(.i, year, state_key, office_key, district_key, candidate_raw, candidate_clean, n_match, clean_present, in_raw_senate), n=Inf, width=200)
cat("distinct office values Senate:", paste(unique(Senate_0622$office), collapse=","), " House:", paste(unique(House_0622$office), collapse=","), "\n")
cat("Senate district values:", paste(head(unique(as.character(Senate_0622$district)),5), collapse=","), "\n")

Senate_h <- Senate_0622_clean_fixed %>% apply_candidate_name_crosswalk(candidate_name_crosswalk)
House_h <- House_0622 %>% apply_candidate_name_crosswalk(candidate_name_crosswalk)

# ---- candidate-level merged table (AHQ L1236-1290)
house_c <- candidate_level_proportions(recalculate_total_votes(House_h, "district")); house_c$Office <- "US House"
sen_c <- candidate_level_proportions(Senate_h); sen_c$Office <- "US Senate"
gov_c <- candidate_level_proportions(recalculate_total_votes(Governor_0622, "statewide")); gov_c$Office <- "Governor"
pres_n <- assign_president_candidate_numbers(drop_president_nonvotes(President_0820))
pres_c <- calculate_cand_num_proportions(pres_n) %>% mutate(office="President") %>%
  rename(Office=office, State=state, District=district, Year=year, Candidate=candidate_name, Party_Detailed=party_detailed,
         Party_Simplified=party_simplified, Candidate_Votes=candidatevotes, Total_Votes=totalvotes, Proportion=proportion) %>%
  select(Office, State, District, Year, Candidate, Party_Detailed, Party_Simplified, Candidate_Votes, Total_Votes, Proportion)
ag_c <- candidate_level_BP_statewide_offices(Attorney_general_full) %>% mutate(Office="Attorney General") %>% select(Office, everything())
sos_c <- candidate_level_BP_statewide_offices(Secretary_of_state_full) %>% mutate(Office="Secretary of State") %>% select(Office, everything())
merged <- rbind(pres_c, sen_c, house_c, gov_c, ag_c, sos_c) %>%
  mutate(Candidate = Candidate %>% fix_suffix_position() %>% humaniformat::format_reverse(), State = toupper(State))
saveRDS(merged, file.path(OUT, "merged_candidate_level_props.rds"))
write_csv(merged, file.path(OUT, "merged_candidate_level_props.csv"))

ov <- tryCatch({validate_candidate_benchmark_overrides(merged, candidate_benchmark_overrides); "OK"}, error=function(e) conditionMessage(e))
cat("override validation:", ov, "\n")
ov_chk <- candidate_benchmark_overrides %>% mutate(District=as.character(District)) %>%
  left_join(merged %>% mutate(District=as.character(District)), by=c("Year","State","Office","District","Candidate"))
print(ov_chk %>% select(Year, State, Office, Candidate, Party_Simplified, Proportion), width=200)
# top candidate in each override contest
top <- merged %>% semi_join(candidate_benchmark_overrides %>% mutate(District=as.character(District)) %>% mutate(District=District), by=c("Year","State","Office")) %>%
  group_by(Year, State, Office) %>% arrange(desc(Proportion)) %>% slice_head(n=3) %>% ungroup()
print(top %>% select(Year, State, Office, Candidate, Party_Simplified, Proportion), n=Inf, width=200)
write_csv(top, file.path(OUT, "override_contests_top3.csv"))

# ---- party-level table for modal exceptions (AHQ L983-1120)
House_pa <- House_0622 %>% filter(!(year == 2014 & state == "FLORIDA" & as.character(district) == "23"))
house_prop <- calculate_state_level_party_proportions(recalculate_total_votes(House_pa, "statewide")) %>% mutate(Office="US House")
senate_prop <- calculate_state_level_party_proportions(Senate_0622_clean_fixed) %>% mutate(Office="US Senate")
gov_cp <- calculate_cand_num_proportions(recalculate_total_votes(Governor_0622, "statewide")) %>% mutate(office="Governor") %>%
  rename(Office=office, State=state, District=district, Year=year, Candidate=candidate_name, Cand_Num=cand_num,
         Party_Detailed=party_detailed, Party_Simplified=party_simplified, Candidate_Votes=candidatevotes, Total_Votes=totalvotes, Proportion=proportion)
pres_cp <- calculate_cand_num_proportions(pres_n) %>% mutate(office="President") %>%
  rename(Office=office, State=state, District=district, Year=year, Candidate=candidate_name, Cand_Num=cand_num,
         Party_Detailed=party_detailed, Party_Simplified=party_simplified, Candidate_Votes=candidatevotes, Total_Votes=totalvotes, Proportion=proportion)
ssen <- make_bp_prop_table(State_legislative_0623 %>% filter(office=="State Senate")) %>% mutate(Office="State Senator")
shou <- make_bp_prop_table(State_legislative_0623 %>% filter(office=="State House")) %>% mutate(Office="State Representative")
agp <- make_bp_prop_table(Attorney_general_full) %>% mutate(Office="Attorney General")
sosp <- make_bp_prop_table(Secretary_of_state_full) %>% mutate(Office="Secretary of State")
mp <- list(gov_cp, ssen, shou, agp, sosp, pres_cp) %>% map(~ .x %>% mutate(Year = as.integer(parse_number(as.character(Year)))) %>% select(-any_of("Candidate_Votes"))) %>% bind_rows()
cpt <- mp %>% group_by(State, Year=as.numeric(Year), Office, Party_Simplified) %>% summarise(Proportion=sum(Proportion, na.rm=TRUE), .groups="drop")
cat("Party_Simplified values in merged party table:", paste(unique(cpt$Party_Simplified), collapse=","), "\n")
print(cpt %>% filter(!Party_Simplified %in% c("DEM","REP","OTHER")))
cpt_w <- cpt %>% filter(Party_Simplified %in% c("DEM","REP","OTHER")) %>% pivot_wider(names_from=Party_Simplified, values_from=Proportion, values_fill=0) %>%
  rename(DEM_Proportion=DEM, REP_Proportion=REP, OTHER_Proportion=OTHER)
allp <- bind_rows(cpt_w, house_prop %>% mutate(Year=as.numeric(Year)), senate_prop %>% mutate(Year=as.numeric(Year)))
write_csv(allp, file.path(OUT, "merged_prop_tables_combined.csv"))
# also write the AG/SoS/SL row-level tables keyed for skip checks
write_csv(State_legislative_0623 %>% mutate(year=year(election_date)) %>% count(state=toupper(state), year, office), file.path(OUT, "sl_office_state_year.csv"))
cat("done\n")
