suppressMessages(library(stringr))
fix_suffix_position <- function(x) {
  suffix_pattern <- "(JR\\.?|II|III|IV|SR\\.?)"
  str_replace(x, paste0("^([^,]+),\\s*(.+?)\\s+", suffix_pattern, "\\s*$"), "\\1 \\3, \\2")
}
x <- c("KOUZOUNAS, DEMI","MALLOY, GERALD","FISCHER, DEB","OSBORN, DAN","KING, ANGUS S., JR.","SANDERS, BERNIE","ZUPAN, LAWRENCE  #","BRAKEY, ERIC L.")
print(humaniformat::format_reverse(fix_suffix_position(x)))
print(stringdist::stringdist(tolower("Demitroula Kouzounas"), tolower("DEMI KOUZOUNAS"), method="jw", p=0))
print(stringdist::stringdist("Demitroula Kouzounas", "DEMI KOUZOUNAS", method="jw", p=0))
print(stringdist::stringdist(tolower("Gerald Malloy"), tolower("GERALD MALLOY"), method="jw", p=0))
