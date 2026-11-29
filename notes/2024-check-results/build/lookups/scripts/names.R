suppressMessages(library(humaniformat))
x <- c("HARRIS, KAMALA D.", "TRUMP, DONALD J.", "BIDEN, JOSEPH R. JR")
print(stringr::str_to_title(format_reverse(x)))
print(format_reverse(x))
