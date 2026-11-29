.libPaths(c("/Users/jdpruett/Repos/CES Accuracy Analysis/renv/library/macos/R-4.4/aarch64-apple-darwin20", .libPaths()))
suppressMessages(library(stringr))
fix_suffix_position <- function(x) {
  suffix_pattern <- "(JR\\.?|II|III|IV|SR\\.?)"
  str_replace(x, paste0("^([^,]+),\\s*(.+?)\\s+", suffix_pattern, "\\s*$"), "\\1 \\3, \\2")
}
x <- c("KOUZOUNAS, DEMI","MALLOY, GERALD","DEMI KOUZOUNAS","GERALD MALLOY","ZUPAN, LAWRENCE  #","BRAKEY, ERIC L.","SUMMERS, CHARLES E., JR.","MACGOVERN, JOHN","KING, ANGUS S., JR.","SANDERS, BERNIE","HARRIS, KAMALA D.","TRUMP, DONALD J.","LOVE, PRESTON, JR.","CASEY, BOB, JR.")
y <- humaniformat::format_reverse(fix_suffix_position(x))
print(data.frame(raw=x, out=y))
