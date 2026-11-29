.libPaths(c("/private/tmp/claude-501/-Users-jdpruett-Repos-CES-Accuracy-Analysis--claude-worktrees-2024-ces-data-validation-d84163/65f05fb8-58b6-4a58-9b90-b4e337bcb08c/scratchpad/scripts/p1_3_statewide/rlib", .libPaths()))
suppressMessages({library(humaniformat);library(stringr);library(stringdist)})
fx<-function(x){str_replace(x, "^([^,]+),\\s*(.+?)\\s+(JR\\.?|II|III|IV|SR\\.?)\\s*$", "\\1 \\3, \\2")}
x<-c("CASEY, BOB, JR.","KING, ANGUS S., JR.","LOVE, PRESTON, JR.","KOUZOUNAS, DEMI","HARRIS, KAMALA D.","KENNEDY, ROBERT F. JR","Cox, Spencer J.","King, Brian Smith","ZUPAN, LAWRENCE  #","MALLOY, GERALD","BLUNT ROCHESTER, LISA","SCATTERED","Write-Ins","Lyman, Phil","FISCHER, DEB")
print(data.frame(x, fx=fx(x), y=format_reverse(fx(x))))
print(stringdist("martha","marhta",method="jw"))
