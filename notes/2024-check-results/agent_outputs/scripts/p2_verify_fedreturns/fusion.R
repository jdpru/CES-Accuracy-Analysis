.libPaths(c("/Users/jdpruett/Repos/CES Accuracy Analysis/renv/library/macos/R-4.4/aarch64-apple-darwin20", .libPaths()))
suppressMessages({library(dplyr); library(tidyr); library(tibble)})
`%notin%` <- Negate(`%in%`)
src <- readLines("/Users/jdpruett/Repos/CES Accuracy Analysis/code/utilities/election_return_utilities.R")
# extract only the functions we need
eval(parse(text = src))
p <- read.csv(commandArgs(TRUE)[1], stringsAsFactors = FALSE, na.strings = "")
p <- p %>% filter(year == 2024, state %in% c("ALABAMA","VERMONT","NEW YORK")) %>%
  mutate(district = "nationwide",
         party_simplified = recode(party_simplified, DEMOCRAT = "DEM", REPUBLICAN = "REP", LIBERTARIAN = "OTHER"))
# drop_president_nonvotes has a stopifnot(nrow(found)==4) for 2008/2012 rows, so replicate its filter step only
out <- p %>% filter(!candidate %in% president_nonvote_rows) %>% group_by(year, state, office, district) %>%
  mutate(totalvotes = sum(candidatevotes, na.rm = TRUE)) %>% ungroup()
leftover <- out$candidate[grepl("BLANK VOTE|UNDER ?VOTE|OVER ?VOTE|VOID", out$candidate)]
cat("leftover caught by regex:", leftover, "\n")
cat("VT rows after nonvote drop:", out$candidate[out$state=="VERMONT"], "\n")
nums <- assign_president_candidate_numbers(out)
cat("AL WRITE-IN present after collapse:", any(nums$state=="ALABAMA" & nums$candidate=="WRITE-IN"), "\n")
props <- calculate_cand_num_proportions(nums)
print(props %>% group_by(state) %>% summarise(sum_prop = sum(proportion), total = max(totalvotes)))
print(props %>% select(state, candidate_name, party_simplified, candidatevotes, totalvotes, proportion), n = 50)
