suppressMessages(library(data.table)); o <- "/private/tmp/claude-501/-Users-jdpruett-Repos-CES-Accuracy-Analysis--claude-worktrees-modest-cerf-ed63f3/68b9a438-be2b-4011-b764-09e432a4190d/scratchpad/blind_lists/"
M<-readRDS(paste0(o,"M.rds"))
f<-function(z) for(i in seq_len(nrow(z))) with(z[i],cat(year,office,state,district,"| n",n,"s",slot,"|",name,"(",party,") ->",lv,cand,"[",cpar,cpd,"]",round(csh,3),cw,"\n"))
cat("== non-A non-D\n"); f(M[!lv%in%c("A","D")][order(lv,year)])
