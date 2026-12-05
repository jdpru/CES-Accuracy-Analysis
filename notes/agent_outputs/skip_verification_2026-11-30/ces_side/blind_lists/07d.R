suppressMessages(library(data.table)); o <- "/private/tmp/claude-501/-Users-jdpruett-Repos-CES-Accuracy-Analysis--claude-worktrees-modest-cerf-ed63f3/68b9a438-be2b-4011-b764-09e432a4190d/scratchpad/blind_lists/"
M<-readRDS(paste0(o,"M.rds")); C<-readRDS(paste0(o,"C.rds"))
f<-function(z) for(i in seq_len(nrow(z))) with(z[i],cat(year,office,state,district,"n",n,"nv",nvote,"s",slot,"|",name,"(",party,") ->",lv,cand,"[",cpar,cpd,"]",round(csh,3),cw,"\n"))
cat("== party mismatch among matched\n")
z<-M[lv!="D"]; z[,ok:=(cp=="D"&grepl("DEM",cpar))|(cp=="R"&grepl("REP",cpar))|(cp=="O"&!grepl("DEM|REP",cpar))]; f(z[ok==FALSE])
cat("\n== D or R label on candidate whose top line / lines include both or mixed OTHER first\n"); f(z[cp=="D"&cpar=="OTHER"|cp=="R"&cpar=="OTHER"])
cat("\n== two CES names to same returns candidate\n"); z2<-z[,.N,.(year,office,state,district,key,pid)][N>1]; print(z2); f(z[z2,on=.(year,office,state,district,key,pid)])
cat("\n== multiple same D/R party names within list\n"); g<-M[cp%in%c("D","R"),.(k=.N),.(year,office,state,district,key,cp)][k>1]; for(i in seq_len(nrow(g))){l<-M[g[i],on=.(year,office,state,district,key)]; cat(g$year[i],g$office[i],g$state[i],g$district[i],"n",l$n[1],":",paste0(l$slot,"/",l$code,":",l$name," (",l$party,")[",l$lv,"]",collapse=" | "),"\n")}
cat("\n== blank name slots w/ party\n"); f(M[name==""])
cat("\n== multi lists\n"); ml<-M[,.(k=uniqueN(key)),.(year,office,state,district)][k>1]; for(i in seq_len(nrow(ml))){print(unique(M[ml[i],on=.(year,office,state,district)][,.(year,office,state,district,n,nvote,key)]))}
cat("\n== D/R slot swap: D-slot order check where slot1 is R & slot2 is D\n"); print(M[cp=="?"])
cat("\n== all A matches where first name tokens differ (nick/prefix)\n")
