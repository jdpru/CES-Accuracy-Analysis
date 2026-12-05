suppressMessages({library(data.table);library(readxl);library(stringi)})
o <- "/private/tmp/claude-501/-Users-jdpruett-Repos-CES-Accuracy-Analysis--claude-worktrees-modest-cerf-ed63f3/68b9a438-be2b-4011-b764-09e432a4190d/scratchpad/blind_lists/"
r<-"data/Benchmarks/Election Returns/"
rd<-function(ff) rbindlist(lapply(ff,function(f) as.data.table(read_excel(paste0(r,f),guess_max=20000))),use.names=TRUE,fill=TRUE)
g<-rd(c("Governor_Returns_2006_2022.xlsx","Governor_Returns_2024.xlsx"))[,.(year,state,office="GOVERNOR",district=NA_integer_,special,conc=NA,candidate,pd=party_detailed,ps=party_simplified,writein,votes=candidatevotes)]
s<-rd(c("US_Senate_Returns_2006_2022.xlsx","US_Senate_Returns_2024.xlsx"))[,.(year,state,office="SENATE",district=NA_integer_,special,conc=concurrent_special,candidate,pd=party_detailed,ps=party_simplified,writein,votes=candidatevotes)]
h<-rd(c("US_House_Returns_2006_2022.xlsx","US_House_Returns_2024.xlsx"))
h<-h[,.(year,state,office="HOUSE",district=as.integer(district),special,conc=concurrent_special,candidate,pd=party_detailed,ps=party_simplified,writein,votes=candidatevotes)]
h[district==0,district:=1L]
a<-rd(c("State_Legislative_and_Constitutional_Offices_2006_2023.xlsx","State_Legislative_and_Constitutional_Offices_2024.xlsx"))[office %in% c("Attorney General","Secretary of State")]
a[,year:=as.integer(format(as.Date(election_date),"%Y"))]
a<-a[year%%2==0]
rm<-as.data.table(read_excel("data/misc./mixed_in_special_election_candidates.xlsx"))
print(a[rm,on=c("state","office_district","candidate","year"),nomatch=0][,.(state,year,office_district,candidate)])
a<-a[!rm,on=c("state","office_district","candidate","year")]
print(a[,.N,.(as.character(election_date))])
a<-a[,.(year,state=toupper(state),office=ifelse(office=="Attorney General","AG","SOS"),district=NA_integer_,special=special_election,conc=as.logical(concurrent_special),candidate,pd=party_original,ps=party_simplified,writein=grepl("write",party_simplified,ignore.case=TRUE)|grepl("write",candidate,ignore.case=TRUE),votes)]
a[,ps:=ifelse(ps=="Democrat","DEM",ifelse(ps=="Republican","REP","OTHER"))]
g[,special:=as.character(special)];s[,special:=as.character(special)];h[,special:=as.character(special)]
R<-rbind(g,s,h,a); R[,special:=special %in% c("TRUE","true")]; R[is.na(conc),conc:=FALSE]; R[,state:=toupper(trimws(state))]
R[,seat:=ifelse(conc&special,"special_concurrent","main")]
R[is.na(writein),writein:=FALSE]
print(R[seat!="main",.N,.(year,state,office,district)])
print(R[special==TRUE,.N,.(year,state,office,district,seat)])
# merge lines per candidate
C<-R[,.(votes=sum(as.numeric(votes),na.rm=TRUE),parties=paste(unique(ps),collapse="/"),pd=paste(unique(pd),collapse="/"),writein=all(writein),nlines=.N,ps_top=ps[which.max(ifelse(is.na(votes),-1,votes))]),.(year,state,office,district,seat,candidate)]
C[,tot:=sum(votes),.(year,state,office,district,seat)]; C[,share:=ifelse(tot>0,votes/tot,NA)]
saveRDS(C,paste0(o,"returns.rds")); print(C[,.N,.(year,office)]); print(C[is.na(candidate)|candidate==""])
print(sort(unique(C[share>0.0&grepl("write|scatter|other|blank|over|under|none|misc|invalid|total|various",candidate,ignore.case=TRUE)]$candidate)))
