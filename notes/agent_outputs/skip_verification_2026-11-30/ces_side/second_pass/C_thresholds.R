source("notes/agent_outputs/skip_verification_2026-11-30/ces_side_second_pass/common.R")
x<-load_sl(); x<-x[x$office%in%c("State House","State Senate","Attorney General","Secretary of State"),]
inp<-read.csv("notes/agent_outputs/skip_verification_2026-11-30/skip_rows_to_verify.csv")
sk<-as.data.frame(read_excel("data/misc./skip_conditions_final.xlsx")); sk$Reason<-ifelse(is.na(sk$Reason),"",sk$Reason)
race<-c("State House"="ST_REP","State Senate"="ST_SENATOR","Attorney General"="AG","Secretary of State"="SECSTATE")
skp<-function(st,yr,of,k="PARTY") {w<-sk$State==st&sk$Year==yr&sk$Race==paste0(race[of],"_",k,"_rc")&sk[["Skip?"]]%in%TRUE; list(s=any(w),r=paste(unique(sk$Reason[w]),collapse=" // "))}
ps<-ifelse(x$party_simplified%in%"Democrat","D",ifelse(x$party_simplified%in%"Republican","R","O"))
po<-tolower(x$party_original); po[is.na(po)]<-""
key<-paste(x$office,x$STATE,x$year,x$office_district,x$district,x$candidate,sep="\r")
hasD<-ave(as.integer(ps=="D"),key,FUN=max)==1; hasR<-ave(as.integer(ps=="R"),key,FUN=max)==1
lab<-ave(as.integer(grepl("dem",po)&grepl("rep",po)),key,FUN=max)==1
x$cross<-(hasD&hasR)|lab; x$pty<-ifelse(hasD,"D",ifelse(hasR,"R","O")); x$key<-key
# WA: "Independent"-type labels that also name a major party
ind<-grepl("\\bind\\b|independent",po); nm<-grepl("\\bdem|\\brep|\\bgop|g\\.o\\.p|independent[ -]+[rd]\\b",po)
x$hyb<-x$STATE=="WASHINGTON"&ind&nm
x$petonly<-x$STATE=="SOUTH CAROLINA"&x$year==2012&grepl("petition",po)&x$pty=="O"
x$petition<-x$STATE=="SOUTH CAROLINA"&x$year==2012&grepl("petition",po)
# broader WA set, for information: any label naming a major party that is not simply that party and not simplified to D/R
x$wide<-x$STATE=="WASHINGTON"&(grepl("dem|rep|gop|g\\.o\\.p|\\(r\\)|\\br\\.|independent[ -]+r\\b",po))&!(po%in%c("democratic party","republican party","(prefers democratic party)","(prefers republican party)"))
stat<-function(st,yr,of,flag,rule){ d<-x[x$STATE==st&x$year==yr&x$office==of,]; f<-d[[flag]]; tot<-sum(d$votes,na.rm=TRUE); cv<-sum(d$votes[f],na.rm=TRUE)
  D<-sum(d$votes[!f&d$pty=="D"],na.rm=TRUE);R<-sum(d$votes[!f&d$pty=="R"],na.rm=TRUE); sh<-cv/tot; mg<-(D-R)/tot
  wr<-sum(d$votes[grepl("write|scatter",paste(d$candidate,d$party_original,d$party_simplified),ignore.case=TRUE)],na.rm=TRUE)
  k<-if(cv/tot<0.01) 0 else floor(100*cv-tot)+1; stopifnot(k==0||(cv/(tot+k)<.01&&cv/(tot+k-1)>=.01))
  s<-skp(st,yr,of);sc<-skp(st,yr,of,"CANDIDATE")
  data.frame(rule=rule,state=st,year=yr,office=of,n_flagged=length(unique(d$key[f])),flagged_votes=cv,total_votes=tot,writein_row_votes=wr,share_pct=sprintf("%.3f",100*sh),
   dem_votes_others=D,rep_votes_others=R,dr_margin_others_pct=sprintf("%.3f",100*mg),meets_1pct=sh>=.01,meets_flip=sh>=abs(mg),rule_excludes=sh>=.01|sh>=abs(mg),
   extra_writein_votes_to_drop_below_1pct=k,excludes_if_below_1pct=sh>=abs(mg),skipped_party=s$s,skipped_candidate=sc$s,skip_reason=substr(s$r,1,200),
   in_input=any(inp$state==st&inp$year==yr&inp$office==of), input_category=paste(inp$category[inp$state==st&inp$year==yr&inp$office==of],collapse=";"),
   labels=if(flag%in%c("hyb","wide","petition")) paste(unique(paste0(d$candidate[f]," [",d$office_district[f],"] ",d$party_original[f]," (",d$party_simplified[f],") ",d$votes[f])),collapse="; ") else "")}
allk<-function(flag) unique(x[x[[flag]],c("STATE","year","office")])
res<-list()
for(q in list(c("cross","dr_cross_nominees"),c("hyb","wa_hybrid_label"),c("petition","sc_2012_petition"))){
 kk<-allk(q[1]); ii<-inp[inp$category==q[2],]; add<-data.frame(STATE=ii$state,year=ii$year,office=ii$office); kk<-unique(rbind(kk,add))
 if(q[1]=="petition") kk<-unique(rbind(kk,data.frame(STATE="SOUTH CAROLINA",year=2012,office=c("State House","State Senate"))))
 kk<-kk[order(kk$STATE,kk$year,kk$office),]
 for(i in seq_len(nrow(kk))) res[[length(res)+1]]<-stat(kk$STATE[i],kk$year[i],kk$office[i],q[1],q[2]) }
kk<-allk("wide"); for(i in seq_len(nrow(kk))) res[[length(res)+1]]<-stat(kk$STATE[i],kk$year[i],kk$office[i],"wide","wa_any_label_naming_party (info only)")
for(of in c("State House","State Senate")) res[[length(res)+1]]<-stat("SOUTH CAROLINA",2012,of,"petonly","sc_2012_petition, only candidates with no D/R line (info only)")
T<-do.call(rbind,res)
T$flag<-""; T$flag[T$rule_excludes&!T$skipped_party&!grepl("info",T$rule)]<-"rule excludes, not skipped"
pat<-c(dr_cross_nominees="cross-filed|both Democratic and Republican|both the Democratic and",wa_hybrid_label="party preference|Independent",sc_2012_petition="petition")
for(r in names(pat)) {w<-T$rule==r&!T$rule_excludes&T$skipped_party&grepl(pat[r],T$skip_reason,ignore.case=TRUE);T$flag[w]<-"rule keeps, skipped for this reason"; w2<-T$rule==r&!T$rule_excludes&T$input_category==r; T$flag[w2]<-"rule keeps, in input under this category"}
write.csv(T,paste0(OUT,"thresholds.csv"),row.names=FALSE)
options(width=250)
v<-c("rule","state","year","office","n_flagged","flagged_votes","total_votes","share_pct","dr_margin_others_pct","meets_1pct","meets_flip","extra_writein_votes_to_drop_below_1pct","skipped_party","skipped_candidate","in_input","flag")
P<-T[,v];names(P)<-c("rule","state","yr","office","n","votes","total","share","margin","m1","mflip","k","sp","sc","inp","flag");P$rule<-substr(P$rule,1,8);print(P,row.names=FALSE)
cat("\nWA labels\n");for(i in which(grepl("^wa|^sc",T$rule))) cat(T$rule[i],T$year[i],T$office[i],":",T$labels[i],"\n")
# skips with reasons of this kind that have no flagged rows
ms<-sk[grepl("_PARTY_rc",sk$Race)&sk[["Skip?"]]%in%TRUE&grepl("cross-filed|cross-nom|both the Democratic|names a major party|petition",sk$Reason,ignore.case=TRUE),]
cat("\nskip rows with such reasons:",nrow(ms),"\n"); of<-names(race)[match(sub("_PARTY_rc","",ms$Race),race)]
kT<-paste(T$state,T$year,T$office)[T$rule_excludes&!grepl("info",T$rule)]; print(ms[!(paste(ms$State,ms$Year,of)%in%kT),c("State","Year","Race")])
cat("\nPARTY vs CANDIDATE skip mismatch:\n"); print(T[T$skipped_party!=T$skipped_candidate,c("rule","state","year","office","skipped_party","skipped_candidate")])
