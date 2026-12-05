source("notes/agent_outputs/skip_verification_2026-11-30/ces_side_second_pass/common.R")
x <- load_sl(); raw <- load_sl(FALSE)
res<-list(); add<-function(sec,st,yr,of,q,v) res[[length(res)+1]]<<-data.frame(section=sec,state=st,year=yr,office=of,quantity=q,value=as.character(v))
con <- function(d) paste(d$candidate,d$party_original,ifelse(is.na(d$votes),"NA",d$votes),sep=" | ",collapse="; ")
contests <- function(sec,st,yr,of) {
  d<-x[x$STATE==st&x$year==yr&x$office==of,]; r<-raw[raw$STATE==st&raw$year==yr&raw$office==of,]
  add(sec,st,yr,of,"rows / contests after removal list",paste(nrow(d),length(unique(d$office_district)),sep=" / "))
  add(sec,st,yr,of,"rows removed by removal list",nrow(r)-nrow(d))
  add(sec,st,yr,of,"rows flagged special / not",paste(sum(d$special_election%in%"TRUE"),sum(!(d$special_election%in%"TRUE")),sep=" / "))
  add(sec,st,yr,of,"election dates",paste(unique(format(d$election_date,"%Y-%m-%d",tz="UTC")),collapse="; "))
  add(sec,st,yr,of,"total votes",sum(d$votes,na.rm=TRUE))
  for(od in unique(d$office_district)) {e<-d[d$office_district==od,]; add(sec,st,yr,of,paste0("contest: ",od," (special=",paste(unique(e$special_election),collapse="/"),")"),con(e))}
  miss<-setdiff(unique(r$office_district),unique(d$office_district)); if(length(miss)) for(od in miss) add(sec,st,yr,of,paste0("contest fully REMOVED by list: ",od),con(r[r$office_district==od,]))
}
for(yr in seq(2006,2016,2)) for(of in c("State House","State Senate")) {
  d<-x[x$STATE=="ARKANSAS"&x$year==yr&x$office==of,]; S<-"arkansas"; a<-function(q,v) add(S,"ARKANSAS",yr,of,q,v)
  od<-unique(d$office_district); g<-split(d,d$office_district)
  nz<-sum(sapply(g,function(e) any(!is.na(e$votes)&e$votes>0)))
  nc<-sapply(g,function(e) length(unique(e$candidate[!grepl("write|scatter",e$candidate,ignore.case=TRUE)]))); nca<-sapply(g,function(e) length(unique(e$candidate)))
  a("office_districts",length(od)); a("distinct district numbers",length(unique(d$district))); a("districts with any nonmissing nonzero votes",nz)
  a("districts with 2+ candidates (distinct names, excl. write-in rows)",sum(nc>=2)); a("districts with 2+ candidates (all rows)",sum(nca>=2)); a("single-candidate districts (excl. write-in rows)",sum(nc==1))
  a("single-candidate districts with nonzero votes",sum(nc==1&sapply(g,function(e) any(!is.na(e$votes)&e$votes>0))))
  a("2+ candidate districts with no votes",sum(nc>=2&!sapply(g,function(e) any(!is.na(e$votes)&e$votes>0))))
  a("rows",nrow(d)); tv<-sum(d$votes,na.rm=TRUE); a("rows with missing votes",sum(is.na(d$votes))); a("total votes",tv)
  for(p in c("Democrat","Republican")) a(paste(p,"share of votes, %"),sprintf("%.3f",100*sum(d$votes[d$party_simplified%in%p],na.rm=TRUE)/tv))
  h<-table(host(d$source_url),useNA="ifany"); a("source host",paste(names(h),h,sep="=",collapse="; ")); a("rows flagged special",sum(d$special_election%in%"TRUE"))
  f<-table(sub(" ?[0-9].*$","",d$office_district)); a("district-name formats",paste(names(f),f,sep="=",collapse="; "))
}
contests("extra","NEW JERSEY",2018,"State House"); contests("extra","KANSAS",2014,"State Senate"); contests("extra","LOUISIANA",2018,"Secretary of State")
inp<-read.csv("notes/agent_outputs/skip_verification_2026-11-30/skip_rows_to_verify.csv")
for(i in which(inp$category=="only_special_elections")) contests("only_special",inp$state[i],inp$year[i],inp$office[i])
B<-do.call(rbind,res); write.csv(B,paste0(OUT,"returns.csv"),row.names=FALSE)
