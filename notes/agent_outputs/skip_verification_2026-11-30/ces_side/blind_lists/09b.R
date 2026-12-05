suppressMessages(library(data.table)); o <- "/private/tmp/claude-501/-Users-jdpruett-Repos-CES-Accuracy-Analysis--claude-worktrees-modest-cerf-ed63f3/68b9a438-be2b-4011-b764-09e432a4190d/scratchpad/blind_lists/"
# whole-list misassignment: for each House list, does it match another district/state better
f<-fread("data/misc./2008 CCES Election File (House and Senate).csv"); print(names(f)); print(f[Election=="H"&`State FIPS Code`==19&District%in%c("5","05")])
M<-readRDS(paste0(o,"M.rds")); m<-M[year==2008&office=="HOUSE"]
