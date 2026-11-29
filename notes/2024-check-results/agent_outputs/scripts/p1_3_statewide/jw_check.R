.libPaths(c("/private/tmp/claude-501/-Users-jdpruett-Repos-CES-Accuracy-Analysis--claude-worktrees-2024-ces-data-validation-d84163/65f05fb8-58b6-4a58-9b90-b4e337bcb08c/scratchpad/scripts/p1_3_statewide/rlib", .libPaths()))
suppressMessages({library(stringdist);library(humaniformat);library(stringr)})
d <- read.csv("/private/tmp/claude-501/-Users-jdpruett-Repos-CES-Accuracy-Analysis--claude-worktrees-2024-ces-data-validation-d84163/65f05fb8-58b6-4a58-9b90-b4e337bcb08c/scratchpad/out/p1_3_statewide/d1_nonexact_matches.csv", stringsAsFactors=FALSE)
fx<-function(x){str_replace(x, "^([^,]+),\\s*(.+?)\\s+(JR\\.?|II|III|IV|SR\\.?)\\s*$", "\\1 \\3, \\2")}
d$r_name <- format_reverse(fx(d$returns_raw))
d$r_jw <- stringdist(tolower(d$ces_name), tolower(d$r_name), method="jw")
d$py_r_name_equal <- d$r_name == d$returns_candidate
cat("max |py-R| jaro:", max(abs(d$r_jw - d$jaro_dist)), " name mismatches:", sum(!d$py_r_name_equal), "\n")
print(d[!d$py_r_name_equal, c("returns_raw","returns_candidate","r_name")])
