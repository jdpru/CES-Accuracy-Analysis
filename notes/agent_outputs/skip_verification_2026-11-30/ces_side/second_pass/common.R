suppressPackageStartupMessages({library(haven); library(readxl)})
CESDIR <- "/Users/jdpruett/Repos/CES Accuracy Analysis/data/CES Data/"
RET <- "data/Benchmarks/Election Returns/"
OUT <- "notes/agent_outputs/skip_verification_2026-11-30/ces_side_second_pass/"
load_sl <- function(remove = TRUE) {
  l <- lapply(c("State_Legislative_and_Constitutional_Offices_2006_2023.xlsx",
                "State_Legislative_and_Constitutional_Offices_2024.xlsx"),
              function(f) as.data.frame(read_excel(paste0(RET, f), guess_max = 200000)))
  x <- rbind(l[[1]], l[[2]][, names(l[[1]])])
  x$year <- as.integer(format(x$election_date, "%Y", tz = "UTC"))
  if (remove) {
    m <- as.data.frame(read_excel("data/misc./mixed_in_special_election_candidates.xlsx"))
    k <- function(d) paste(d$state, d$office_district, d$candidate, as.integer(d$year), sep = "\r")
    x$removed <- k(x) %in% k(m)
    x <- x[!x$removed, ]
  }
  x$STATE <- toupper(x$state)
  x
}
host <- function(u) sub("^www\\.", "", sub("^[a-z]+://([^/]+).*$", "\\1", tolower(u)))
