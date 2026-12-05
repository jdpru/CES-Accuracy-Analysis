suppressMessages(library(data.table)); o <- "/private/tmp/claude-501/-Users-jdpruett-Repos-CES-Accuracy-Analysis--claude-worktrees-modest-cerf-ed63f3/68b9a438-be2b-4011-b764-09e432a4190d/scratchpad/blind_lists/"
M<-readRDS(paste0(o,"M.rds")); C<-readRDS(paste0(o,"C.rds"))
wi<-function(x) grepl("^(write|scatter|scattered|all others|others?$|misc|blank|none of|writein|other write|other - misc|various|write-in)",x,ignore.case=TRUE)
C[,junk:=wi(candidate)]
u<-unique(C[,.(year,office,state,district,seat)])
sh<-function(y,of,s,d){z<-M[year==y&office==of&state==s]; if(of=="HOUSE") z<-z[district==d]; z}
cat("== units with D/R returns candidate not matched by any list, or no list\n")
for(i in seq_len(nrow(u))){g<-u[i]; if(g$office%in%c("AG","SOS")&&g$year<2018) next
 r<-C[g,on=.(year,office,state,district,seat)]
 l<- if(g$office=="SENATE") M[year==g$year&office%in%c("SENATE","SENATE2")&state==g$state&seat==g$seat] else sh(g$year,g$office,g$state,g$district)
 miss<-r[grepl("DEM|REP",parties)&!pid%in%l$pid&!junk]
 if(nrow(l)==0||nrow(miss)>0) cat(sprintf("\n%d %s %s %s %s n=%s nvote=%s\n  CES: %s\n  RET: %s\n",g$year,g$office,g$state,g$district,g$seat,paste(unique(l$n),collapse="/"),paste(unique(l$nvote),collapse="/"),if(nrow(l)) paste0(l$slot,":",l$name," (",l$party,")[",l$lv,"]",collapse=" | ") else "NO LIST",paste0(ifelse(r$pid%in%miss$pid,"**",""),r$candidate," (",r$parties,") ",round(100*r$share,1),ifelse(r$writein,"w",""),collapse=" | ")))
}
