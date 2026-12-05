source("notes/agent_outputs/skip_verification_2026-11-30/ces_side_second_pass/common.R")
files <- c("2006"="cces_2006_common.dta","2008"="cces_2008_common.dta","2010"="cces_2010_common_validated.dta",
 "2014"="CCES14_Common_Content_Validated.dta","2018"="cces18_common_vv.dta","2020"="CES20_Common_OUTPUT_vv.dta",
 "2022"="CCES22_Common_OUTPUT_vv_topost.dta")
cit <- c("2006"="v3086","2008"="CC332","2010"="V263","2014"="immstat","2018"="immstat","2020"="immstat","2022"="immstat")
stv <- c("2006"="v1002","2008"="V259","2010"="V206_post","2014"="inputstate_post","2018"="inputstate_post","2020"="inputstate_post","2022"="inputstate_post")
post <- c("2006"="v4001","2008"=NA,"2010"="V206_post","2014"="inputstate_post","2018"="tookpost","2020"="tookpost","2022"="tookpost")
fips <- c("ARKANSAS"=5,"ALASKA"=2,"NORTH DAKOTA"=38,"NEW YORK"=36,"LOUISIANA"=22,"KENTUCKY"=21,"NEW JERSEY"=34,"ALABAMA"=1,"MISSISSIPPI"=28,"KANSAS"=20)
ga <- function(i,p="") list(n=sprintf("%sCand%dName",p,1:i), p=sprintf("%sCand%dParty",p,1:i))
J <- list(
 list("ARKANSAS",2008,"State House","CC414_1"), list("ARKANSAS",2008,"State Senate","CC414_2"),
 list("ARKANSAS",2010,"State House","CC413d"), list("ARKANSAS",2010,"State Senate","CC413c"),
 list("DISTRICT OF COLUMBIA",2006,"US House","v4015", names=c("v5001","v5003"), parties=c("v5002","v5004"), codes=c(NA,NA)),
 list("ALASKA",2014,"Governor","CC411", names=c("GovCand1Name_post","GovCand2Name_post"), parties=c("GovCand1Party_post","GovCand2Party_post"), codes=1:2, open="CC411_t", extra=c("GovCand1Name","GovCand2Name")),
 list("NORTH DAKOTA",2022,"Secretary of State","CC22_414b", names=sprintf("SecCand%dName",1:3), parties=sprintf("SecCand%dParty",1:3), codes=1:3),
 list("NEW YORK",2022,"Secretary of State","CC22_414b", names=sprintf("SecCand%dName",1:3), parties=sprintf("SecCand%dParty",1:3), codes=1:3),
 list("LOUISIANA",2018,"Secretary of State","CC18_420b", names=sprintf("SecCand%dName",1:2), parties=sprintf("SecCand%dParty",1:2), codes=1:2),
 list("LOUISIANA",2018,"Attorney General","CC18_420a", names=sprintf("AttCand%dName",1:2), parties=sprintf("AttCand%dParty",1:2), codes=1:2),
 list("KENTUCKY",2018,"Secretary of State","CC18_420b", names=sprintf("SecCand%dName",1:2), parties=sprintf("SecCand%dParty",1:2), codes=1:2),
 list("KENTUCKY",2018,"Attorney General","CC18_420a", names=sprintf("AttCand%dName",1:2), parties=sprintf("AttCand%dParty",1:2), codes=1:2),
 list("NEW JERSEY",2018,"State House","CC18_413d"), list("ALABAMA",2020,"State House","CC20_415d"),
 list("MISSISSIPPI",2020,"State Senate","CC20_415c"), list("KANSAS",2022,"State Senate","CC22_415c"))
# returns for names
sl <- load_sl()
gov <- as.data.frame(read_excel(paste0(RET,"Governor_Returns_2006_2022.xlsx"),guess_max=1e5))
hou <- as.data.frame(read_excel(paste0(RET,"US_House_Returns_2006_2022.xlsx"),guess_max=1e5))
R <- rbind(data.frame(state=sl$STATE,year=sl$year,office=sl$office,cand=sl$candidate,votes=sl$votes,date=format(sl$election_date,"%Y-%m-%d",tz="UTC")),
  data.frame(state=gov$state,year=gov$year,office="Governor",cand=gov$candidate,votes=gov$candidatevotes,date=gov$stage),
  data.frame(state=hou$state,year=hou$year,office="US House",cand=hou$candidate,votes=hou$candidatevotes,date=hou$stage))
toks <- function(s){ s<-tolower(iconv(s,"UTF-8","ASCII//TRANSLIT")); if(is.na(s)) return(c("","")); s<-gsub("['`\"^~]","",s)
  comma<-grepl(",",s); if(comma){pp<-strsplit(s,",")[[1]]; if(!grepl("^ *(jr|sr|ii|iii|iv)\\.? *$",pp[2])) s<-paste(pp[-1],pp[1],collapse=" ")}
  w<-strsplit(gsub("[^a-z ]"," ",s)," +")[[1]]; w<-w[w!="" & !(w %in% c("jr","sr","ii","iii","iv"))]; if(!length(w)) return(c("","")); c(w[1],w[length(w)])}
tk <- t(vapply(R$cand,toks,c("",""))); R$first<-tk[,1]; R$last<-tk[,2]
match_name <- function(nm,st,yr,of){ t<-toks(nm); if(t[2]=="") return("blank")
  same<-R[R$state==st&R$year==yr&R$office==of&R$last==t[2],]
  if(nrow(same)) return(paste0("same state-office-year: ",paste(unique(same$cand),collapse="; ")))
  oth<-R[R$year==yr&R$office==of&R$last==t[2]&R$first==t[1],]
  if(nrow(oth)) return(paste0("OTHER STATE same office-year: ",paste(unique(paste(oth$state,oth$cand,oth$votes)),collapse="; ")))
  any_<-R[R$last==t[2]&R$first==t[1]&R$year>=yr-6&R$year<=yr+6,]
  if(nrow(any_)) return(paste0("not in office-year; elsewhere: ",paste(head(unique(paste(any_$state,any_$year,any_$office,any_$cand)),6),collapse="; ")))
  l<-R[R$state==st&R$year==yr&R$last==t[2],]; "no match anywhere"}
res <- list(); add <- function(st,yr,of,q,v) res[[length(res)+1]] <<- data.frame(state=st,year=yr,office=of,quantity=q,value=as.character(v))
cache <- list()
for (j in J) { st<-j[[1]]; y<-as.character(j[[2]]); of<-j[[3]]; it<-j[[4]]
  if (is.null(cache[[y]])) { need <- unique(c(cit[y],stv[y],na.omit(post[y]),unlist(lapply(J[sapply(J,function(q) q[[2]]==as.integer(y))],function(q) c(q[[4]],q$names,q$parties,q$open,q$extra)))))
    cache[[y]] <- read_dta(paste0(CESDIR,files[y]),col_select=tidyselect::all_of(unname(need))) }
  d <- cache[[y]]; s <- d[[stv[y]]]
  if (y=="2006") instate <- s %in% "DC" else { lb<-attr(s,"labels"); code<-unname(fips[st]); 
     if(!is.null(lb)) {cl<-lb[toupper(names(lb))==st]; if(length(cl)&&cl[1]!=code) message(st,y," label code ",cl)}; instate <- as.numeric(s) %in% code }
  nc <- as.numeric(d[[cit[y]]]) %in% 2
  add(st,y,of,"CES item",paste0(it," [",attr(d[[it]],"label"),"]"))
  add(st,y,of,"respondents in state incl. noncitizens",sum(instate)); add(st,y,of,"noncitizens dropped",sum(instate&nc))
  x <- d[instate&!nc,]; n<-nrow(x); add(st,y,of,"respondents in state (post-state, noncitizens dropped)",n)
  if(!is.na(post[y])&& post[y] %in% c("tookpost","v4001")){tt<-table(as.numeric(x[[post[y]]]),useNA="ifany"); lb<-attr(d[[post[y]]],"labels"); add(st,y,of,paste0("post-wave variable ",post[y]),paste(names(tt),names(lb)[match(names(tt),lb)],tt,sep="=",collapse="; "))}
  v <- as.numeric(x[[it]]); lb <- attr(d[[it]],"labels")
  for (cd in sort(unique(c(v,unname(lb))),na.last=TRUE)) add(st,y,of,paste0("code ",cd," (",ifelse(is.na(cd),"NA",ifelse(cd %in% lb,names(lb)[match(cd,lb)],"unlabelled")),")"),if(is.na(cd)) sum(is.na(v)) else sum(v %in% cd))
  if (is.null(j$names)) { add(st,y,of,"names shown","none (generic party item)"); add(st,y,of,"answered D",sum(v%in%1)); add(st,y,of,"answered R",sum(v%in%2)); add(st,y,of,"answered other",sum(v%in%3)); add(st,y,of,"answered D/R/other",sum(v%in%1:3))
  } else {
   if (it=="v4015") { add(st,y,of,"answered D",sum(v%in%1)); add(st,y,of,"answered R",sum(v%in%2)); add(st,y,of,"answered other (6/7/8)",sum(v%in%6:8)); add(st,y,of,"answered D/R/other",sum(v%in%c(1,2,6,7,8)))
   } else {
     op <- setdiff(lb[grepl("^Other$",names(lb))],c()); pv <- rep(NA_character_,n)
     for(k in seq_along(j$names)) {w<-v%in%j$codes[k]; pv[w]<-as.character(as_factor(x[[j$parties[k]]]))[w]}
     if (it=="CC411") pv[v%in%3]<-"Cand3 (no variable)"
     pv[v%in%op]<-"Other (code)"; t2<-table(pv); for(q in names(t2)) add(st,y,of,paste0("answered: shown party [",q,"]"),t2[[q]]); add(st,y,of,"answered candidate or Other",sum(!is.na(pv))) }
   for(k in seq_along(j$names)) { nm<-as.character(as_factor(x[[j$names[k]]])); pr<-as.character(as_factor(x[[j$parties[k]]])); nm[is.na(nm)]<-"" ; pr[is.na(pr)]<-""
     for(g in unique(paste(nm,pr,sep="\r"))) {w<-paste(nm,pr,sep="\r")==g; a<-strsplit(paste0(g,"\r "),"\r")[[1]]
       add(st,y,of,paste0("shown ",j$names[k]," = [",a[1],"] party [",a[2],"]: n respondents carrying it"),sum(w))
       if(!is.na(j$codes[k])) add(st,y,of,paste0("shown ",j$names[k]," = [",a[1],"]: n chose"),sum(w&v%in%j$codes[k]))
       if(a[1]!="") add(st,y,of,paste0("shown ",j$names[k]," = [",a[1],"]: match in returns"),match_name(a[1],st,as.integer(y),of)) } }
   if(!is.null(j$extra)) for(e in j$extra){t3<-table(x[[e]]);add(st,y,of,paste0("pre-wave ",e),paste(names(t3),t3,sep="=",collapse="; "))}
   if(!is.null(j$open)) {t3<-sort(table(tolower(trimws(x[[j$open]][v%in%7]))),decreasing=TRUE); add(st,y,of,paste0("open text ",j$open," among Other"),paste(names(t3),t3,sep="=",collapse="; "))}
   rr<-R[R$state==st&R$year==as.integer(y)&R$office==of,]; add(st,y,of,"our returns rows",if(nrow(rr)) paste(rr$cand,rr$votes,rr$date,sep=" | ",collapse="; ") else "none")
   if(!is.null(j$codes)&&!is.na(j$codes[1])) { # where else in the file the shown names are used
     al<-as.character(as_factor(d[[j$names[1]]])); fs<-as.numeric(s); for(nn in unique(as.character(as_factor(x[[j$names[1]]])))) if(!is.na(nn)&&nn!="") {z<-table(fs[al%in%nn]);add(st,y,of,paste0("post-state FIPS of everyone shown [",nn,"]"),paste(names(z),z,sep="=",collapse="; "))}}
  } }
write.csv(do.call(rbind,res),paste0(OUT,"counts.csv"),row.names=FALSE)
# 2008 which-item check
d<-cache[["2008"]]
for(p in c("CC414_1","CC414_2")) message(p,": ",attr(d[[p]],"label"))
for(f in c(5,26,27,31)) {w<-as.numeric(d$V259)%in%f; cat("FIPS",f,"_1:",table(factor(as.numeric(d$CC414_1[w]),c(1,2,3,5,6,8,9)))," _2:",table(factor(as.numeric(d$CC414_2[w]),c(1,2,3,5,6,8,9))),"\n")}
