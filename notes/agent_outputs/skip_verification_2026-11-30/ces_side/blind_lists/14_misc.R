suppressMessages(library(data.table)); o <- "/private/tmp/claude-501/-Users-jdpruett-Repos-CES-Accuracy-Analysis--claude-worktrees-modest-cerf-ed63f3/68b9a438-be2b-4011-b764-09e432a4190d/scratchpad/blind_lists/"
A<-readRDS(paste0(o,"resp.rds")); M<-readRDS(paste0(o,"M.rds")); C<-readRDS(paste0(o,"C.rds")); X<-readRDS(paste0(o,"X.rds"))
h<-A[year==2006&office=="HOUSE"]; h[,`:=`(hasD=grepl("~Democrat",key),hasR=grepl("~Republican",key))]
print(h[!is.na(vote),.N,.(hasD,hasR,vote)][order(hasD,hasR,vote)])
cat("House06 code 6/7/8 by district: n districts",uniqueN(h[vote%in%6:8,paste(state,district)]),"\n"); print(h[vote%in%7:8,.N,.(state,district,vote)]); 
u<-h[,.(c6=sum(vote==6,na.rm=T),n=.N),.(state,district,hasD,hasR)]; print(u[,.(districts=.N,with6=sum(c6>0)),.(hasD,hasR)])
print(A[year==2006&office=="GOVERNOR"&vote%in%6:7,.N,.(state,vote)]); print(A[year==2006&office=="SENATE"&vote%in%6:9,.N,.(state,vote)])
terr<-c("GUAM","AMERICAN SAMOA","PUERTO RICO","VIRGIN ISLANDS","NORTHERN MARIANA ISLANDS")
z<-C[share>=.08&!grepl("DEM|REP",parties)&!pid%in%M$pid&!state%in%terr&!(office%in%c("AG","SOS")&year<2018)&!grepl("^(scatter|write|writein|others)",candidate,ignore.case=TRUE)]
z<-z[!(year==2022&office=="AG"&state=="NEBRASKA")]; setorder(z,year,office,state); fwrite(z[,.(year,office,state,district,candidate,pd,share=round(share,4),writein)],paste0(o,"nonmajor_candidates_8pct_plus_not_offered.csv")); cat(nrow(z),"\n")
cat("DR writeins unmatched >=1%\n"); w<-C[writein==TRUE&grepl("DEM|REP",parties)&!pid%in%M$pid&!state%in%terr&share>=.01&!grepl("^(scatter|write)",candidate,ignore.case=T)]; print(w[,.(year,office,state,district,candidate,parties,share)])
cat("zero-vote or <0.1% nonwritein DR unmatched\n"); w<-C[writein==FALSE&grepl("DEM|REP",parties)&!pid%in%M$pid&!state%in%terr&share<.001&!(office%in%c("AG","SOS")&year<2018)]; print(w[,.(year,office,state,district,candidate,share)])
cat("other vote codes nonslot 2010+ House with labels; blank label ones\n")
cat("2008 rows by item NA where returns contested\n"); s<-X[year==2008&office=="HOUSE"&n_choosing_a_candidate==0]; print(s[,.(state,district,n_post_respondents_in_unit,mismatch_type,substr(returns_list,1,120))])
