suppressMessages({library(data.table);library(stringi)}); o <- "/private/tmp/claude-501/-Users-jdpruett-Repos-CES-Accuracy-Analysis--claude-worktrees-modest-cerf-ed63f3/68b9a438-be2b-4011-b764-09e432a4190d/scratchpad/blind_lists/"
M<-readRDS(paste0(o,"M.rds"));nz<-function(s){s<-stri_trans_general(s,"Latin-ASCII");s<-tolower(s);s<-gsub("['`’]","",s);trimws(gsub(" +"," ",gsub("[^a-z ]"," ",s)))}
A<-unique(M[lv=="A",.(name,cand)]); A[,k:=mapply(function(a,b){x<-strsplit(nz(a)," ")[[1]];y<-strsplit(nz(b)," ")[[1]];x<-x[nchar(x)>1];y<-y[nchar(y)>1]; sum(x%in%y)},name,cand)]
z<-A[k<2]; cat(nrow(z),"\n"); z[,s:=paste0(name,"=",cand)]; cat(paste(z$s,collapse=" ; "))
