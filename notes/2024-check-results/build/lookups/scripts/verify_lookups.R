# Read every edited lookup the way analysisHQ.Rmd reads it (run from the main
# checkout for renv; files are read from the worktree by absolute path).
suppressMessages({
  library(readxl); library(readr); library(dplyr); library(openxlsx); library(tidyr); library(tibble); library(rlang)
})
options(width = 200, pillar.width = 200)
R <- "/Users/jdpruett/Repos/CES Accuracy Analysis/.claude/worktrees/2024-ces-data-validation-d84163"
cb <- file.path(R, "code/CODEBOOK.xlsm")

cat("readxl", as.character(packageVersion("readxl")), "\n")
cat("== CODEBOOK.xlsm sheets:", paste(excel_sheets(cb), collapse = ", "), "\n")

read_ces <- function(sheet) {
  x <- read_excel(cb, sheet = sheet, skip = 1, .name_repair = "minimal")
  list(ces = x[, 7:12], cps = x[, 1:6])
}
summ <- function(sheet) {
  s <- read_ces(sheet)
  out <- list()
  for (side in c("ces", "cps")) {
    d <- s[[side]] %>% filter(!is.na(Variable.name), trimws(Variable.name) != "")
    d$side <- side
    out[[side]] <- d
  }
  bind_rows(out)
}
s24 <- summ("24"); s22 <- summ("22")
for (nm in c("22", "24")) {
  d <- if (nm == "24") s24 else s22
  cat(sprintf("sheet %s: %d variable rows (CES %d, CPS %d); Codes NA: %d; New.labels NA: %d; Codes/New.labels length mismatch: %d\n",
              nm, nrow(d), sum(d$side == "ces"), sum(d$side == "cps"),
              sum(is.na(d$Codes)), sum(is.na(d$New.labels)),
              sum(lengths(strsplit(as.character(d$Codes), ",")) != lengths(strsplit(as.character(d$New.labels), ",")))))
}
cat("\nCES side of sheet 24 as readxl reads it (Variable.name rows):\n")
print(as.data.frame(s24 %>% filter(side == "ces") %>% select(Mother.variable, Variable.name, Codes, New.labels)), right = FALSE)
cat("\nCES Variable.name set identical to sheet 22 (plus PRES):",
    identical(sort(setdiff(s24$Variable.name[s24$side == "ces"], c("PRES_CANDIDATE_rc", "PRES_PARTY_rc"))),
              sort(s22$Variable.name[s22$side == "ces"])), "\n")
cat("CPS side of 24 identical to 22:", identical(as.data.frame(read_ces("24")$cps), as.data.frame(read_ces("22")$cps)), "\n")
cmp <- full_join(s22 %>% filter(side == "ces") %>% select(Variable.name, M22 = Mother.variable, C22 = Codes, L22 = New.labels),
                 s24 %>% filter(side == "ces") %>% select(Variable.name, M24 = Mother.variable, C24 = Codes, L24 = New.labels),
                 by = "Variable.name") %>%
  filter(is.na(C22) | is.na(C24) | C22 != C24 | L22 != L24 | M22 != M24)
cat("\nCES variables whose mother/codes/labels differ between 22 and 24:\n")
print(as.data.frame(cmp), right = FALSE)

# the recode itself, on a tiny frame, through the pipeline's own functions
source(file.path(R, "code/utilities/recoding_utilities.R"))
ces24cb <- read_excel(cb, sheet = "24", skip = 1, .name_repair = "minimal")[, 7:12]
toy <- data.frame(CC24_410 = c(1, 2, 3, 5, 6, 8, 9, NA), CC24_368 = c(1, 2, 3, 4, 5, 6, NA, 1))
key <- ces24cb %>% filter(Variable.name %in% c("PRES_CANDIDATE_rc", "PRES_PARTY_rc", "VOTERES_rc"))
res <- recode.df(toy, key)
cat("\nrecode.df on a toy frame with the sheet-24 rows:\n"); print(res)

cat("\n== ces_weighting_stage_variables.csv\n")
st <- read_csv(file.path(R, "data/misc./ces_weighting_stage_variables.csv"),
  col_types = cols(Year = col_integer(), Variable = col_character(), Guide_Variable = col_character(),
                   Used_in_Target_Strata = col_logical(), Used_in_Matching = col_logical(),
                   Used_in_Stage1_Weighting = col_logical(), Stage1_Weighting_Method = col_character(),
                   Used_in_PostStratification = col_logical(), Notes = col_character()),
  na = c("", "NA"), show_col_types = FALSE)
cat("parse problems:", nrow(problems(st)), "; rows per year:\n"); print(table(st$Year))
cat("duplicate Year x Variable:", nrow(st %>% count(Year, Variable) %>% filter(n > 1)), "\n")
print(as.data.frame(st %>% filter(Year == 2024) %>% mutate(Primary = coalesce(Used_in_Stage1_Weighting, FALSE) | coalesce(Used_in_PostStratification, FALSE)) %>%
  select(Variable, Used_in_Target_Strata, Used_in_Matching, Used_in_Stage1_Weighting, Used_in_PostStratification, Primary)))

cat("\n== skip_conditions_final.xlsx (openxlsx::read.xlsx, as AHQ)\n")
sk <- read.xlsx(file.path(R, "data/misc./skip_conditions_final.xlsx"))
cat("rows", nrow(sk), "; class Skip?", class(sk$`Skip?`), "; Year", class(sk$Year), "\n")
print(as.data.frame(sk %>% filter(Year == 2024) %>% count(State, `Skip?`)))
cat("2024 duplicate State-Year-Race:", nrow(sk %>% filter(Year == 2024) %>% count(State, Year, Race) %>% filter(n > 1)), "\n")

cat("\n== cross_nominee_party.xlsx\n")
cn <- read_excel(file.path(R, "data/misc./cross_nominee_party.xlsx"))
print(tail(as.data.frame(cn[, 1:6]), 3))

cat("\n== CES_Reported_Errors.xlsx\n")
re <- read_excel(file.path(R, "data/misc./CES_Reported_Errors.xlsx"))
print(as.data.frame(re %>% filter(Year >= 2022) %>% select(1:3)))

cat("\n== VEP_including_ineligible_felons.xlsx (as AHQ)\n")
vep <- file.path(R, "data/Benchmarks/VEP_including_ineligible_felons.xlsx")
tn <- read_excel(vep, sheet = "National")
ts <- read_excel(vep, sheet = "Statewide", skip = 1, .name_repair = "unique_quiet") %>%
  select(1:11) %>% slice(-n()) %>% mutate(State = toupper(State))
stopifnot(nrow(ts) == 51, tail(ts$State, 1) == "WYOMING",
          setequal(ts$State, toupper(c(state.name, "District of Columbia"))))
cat("statewide stopifnot passed; columns:", paste(names(ts), collapse = " | "), "\n")
print(as.data.frame(ts %>% filter(State %in% c("ALABAMA", "TENNESSEE")) %>% select(State, `2022`, `2024`)), digits = 15)
print(as.data.frame(tn[1:10, ]), digits = 15)
full <- read_excel(vep, sheet = "Statewide", skip = 1, .name_repair = "unique_quiet")
cat("ncol(Statewide)", ncol(full), "; last column name:", tail(names(full), 1), "\n")
print(table(full[[ncol(full)]], useNA = "ifany"))
