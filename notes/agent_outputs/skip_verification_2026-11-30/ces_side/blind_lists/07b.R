suppressMessages(library(data.table)); o <- "/private/tmp/claude-501/-Users-jdpruett-Repos-CES-Accuracy-Analysis--claude-worktrees-modest-cerf-ed63f3/68b9a438-be2b-4011-b764-09e432a4190d/scratchpad/blind_lists/"
M<-readRDS(paste0(o,"M.rds")); C<-readRDS(paste0(o,"C.rds"))
gr<-unique(M[lv=="D",.(year,office,state,district,key)])
for(i in seq_len(nrow(gr))){g<-gr[i]; l<-M[g,on=.(year,office,state,district,key)]
 cat(sprintf("\n%d %s %s %s n=%d nvote=%d\n",g$year,g$office,g$state,g$district,l$n[1],l$nvote[1]))
 cat("  CES:",paste0(l$slot,":",l$name," (",l$party,")[",l$lv,"]",collapse=" | "),"\n")
 r<- if(g$office=="HOUSE") C[year==g$year&office=="HOUSE"&state==g$state&district==g$district] else C[year==g$year&office==sub("2$","",g$office)&state==g$state]
 cat("  RET:",if(nrow(r)) paste0(r$candidate," (",r$parties,if(uniqueN(r$seat)>1) substr(r$seat,1,4),") ",round(100*r$share,1),ifelse(r$writein,"w",""),collapse=" | ") else "NONE","\n")}
