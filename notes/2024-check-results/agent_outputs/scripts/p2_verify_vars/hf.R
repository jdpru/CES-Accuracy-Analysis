L <- "/Users/jdpruett/Repos/CES Accuracy Analysis/renv/library/macos/R-4.4/aarch64-apple-darwin20"
.libPaths(c(L, .libPaths()))
suppressMessages({library(stringr); library(humaniformat); library(stringdist)})
cat("humaniformat", as.character(packageVersion("humaniformat")), "from", find.package("humaniformat"), "\n")
fix_suffix_position <- function(x) {
  suffix_pattern <- "(JR\\.?|II|III|IV|SR\\.?)"
  str_replace(x, paste0("^([^,]+),\\s*(.+?)\\s+", suffix_pattern, "\\s*$"), "\\1 \\3, \\2")
}
x <- c("HARRIS, KAMALA D.","TRUMP, DONALD J.","BIDEN, JOSEPH R. JR","BIDEN, JOSEPH R. JR.","KENNEDY, ROBERT F. JR","STEIN, JILL","WEST, CORNEL","OLIVER, CHASE")
y <- format_reverse(fix_suffix_position(x))
print(data.frame(x, fixed=fix_suffix_position(x), out=y))
lab <- c("Kamala D. Harris","Donald J. Trump","Joseph R. Jr. Biden")
cat("exact (ci):\n"); print(sapply(lab, function(l) any(tolower(y)==tolower(l))))
print(stringdist(tolower("Joseph R. Jr. Biden"), tolower(y[3]), method="jw", p=0))
