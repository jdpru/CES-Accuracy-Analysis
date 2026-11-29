suppressPackageStartupMessages({library(readxl); library(dplyr)})
R <- "/Users/jdpruett/Repos/CES Accuracy Analysis/.claude/worktrees/2024-ces-data-validation-d84163/data/Benchmarks/Election Returns/"
pairs <- list(c("President_Returns_2008_2020.xlsx","President_Returns_2024.xlsx",""),
              c("US_Senate_Returns_2006_2022.xlsx","US_Senate_Returns_2024.xlsx",""),
              c("US_House_Returns_2006_2022.xlsx","US_House_Returns_2024.xlsx","g"),
              c("Governor_Returns_2006_2022.xlsx","Governor_Returns_2024.xlsx",""))
for (p in pairs) {
  gm <- if (p[3] == "g") 20000 else 1000
  a <- read_excel(paste0(R, p[1]), guess_max = gm); b <- read_excel(paste0(R, p[2]), guess_max = gm)
  ca <- sapply(a, function(x) class(x)[1]); cb <- sapply(b, function(x) class(x)[1])
  cat(p[2], ": names identical =", identical(names(a), names(b)), "| classes identical =", identical(ca, cb), "\n")
  d <- which(ca != cb); if (length(d)) print(rbind(old = ca[d], new = cb[d]))
  bb <- tryCatch({x <- bind_rows(a, b); paste("bind_rows OK,", nrow(x), "rows")}, error = function(e) paste("bind_rows ERROR:", conditionMessage(e)))
  cat("   ", bb, "\n")
}
s <- read_excel(paste0(R, "US_Senate_Returns_2024.xlsx"))
cat("Senate 2024 rows after AHQ filter (drop concurrent_special & special):", nrow(filter(s, !(concurrent_special == TRUE & special == TRUE))), "\n")
