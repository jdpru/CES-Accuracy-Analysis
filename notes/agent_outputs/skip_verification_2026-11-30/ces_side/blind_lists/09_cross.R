suppressMessages({library(data.table);library(stringdist);library(stringi);library(readxl)}); o <- "/private/tmp/claude-501/-Users-jdpruett-Repos-CES-Accuracy-Analysis--claude-worktrees-modest-cerf-ed63f3/68b9a438-be2b-4011-b764-09e432a4190d/scratchpad/blind_lists/"
src<-paste(readLines(paste0(o,"06_match.R")),collapse="\n"); a<-regexpr("suf<-c",src); b<-regexpr("pc<-function",src); eval(parse(text=substr(src,a,b-1)))
M<-readRDS(paste0(o,"M.rds")); C<-readRDS(paste0(o,"C.rds"))
z<-unique(M[lv=="D"&cp%in%c("D","R","O"),.(year,office,state,district,name,party,nret)])
lk<-sapply(C$candidate,function(s) paste(lastp(s)$last,collapse=" ")); C[,ln:=lk]
res<-list()
for(i in seq_len(nrow(z))){w<-z[i]; ll<-lastp(w$name)$last; cc<-C[abs(year-w$year)<=4][stringdist(ln,paste(ll,collapse=" "),"jw")<.12|sapply(ln,function(q) any(strsplit(q," ")[[1]]%in%ll))]
 if(nrow(cc)==0) {cat(w$year,w$office,w$state,w$district,w$name,": none\n"); next}
 cc[,lv:=sapply(candidate,function(q) lev(w$name,q))]; cc<-cc[lv%in%c("A","B1","C1","B3","C4")]; if(nrow(cc)==0){cat(w$year,w$office,w$state,w$district,w$name,": none\n");next}
 cc<-cc[order(state!=w$state)]
 cat(w$year,w$office,w$state,w$district,w$name,"(",w$party,"):",paste0(cc$year," ",cc$office," ",cc$state," ",cc$district," ",cc$candidate,"[",cc$lv,"]",collapse="; ")|>substr(1,420),"\n")}
