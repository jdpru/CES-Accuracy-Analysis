suppressMessages({library(data.table);library(stringi)}); o <- "/private/tmp/claude-501/-Users-jdpruett-Repos-CES-Accuracy-Analysis--claude-worktrees-modest-cerf-ed63f3/68b9a438-be2b-4011-b764-09e432a4190d/scratchpad/blind_lists/"
M<-readRDS(paste0(o,"M.rds")); C<-readRDS(paste0(o,"C.rds")); A<-readRDS(paste0(o,"resp.rds")); sp<-readRDS(paste0(o,"spec.rds"))
C[state=="DISTRICT OF COLUMBI",state:="DISTRICT OF COLUMBIA"]
terr<-c("GUAM","AMERICAN SAMOA","PUERTO RICO","VIRGIN ISLANDS","NORTHERN MARIANA ISLANDS"); C<-C[!state%in%terr]
wi<-function(x) grepl("^(write|scatter|all others|others?$|misc|blank|none of|none$|writein|other write|other - misc|various)",x,ignore.case=TRUE)
C[,junk:=wi(candidate)]
M[grepl("^(Independent|No Party)",party),cp:="O"]
meta<-{mm<-strsplit(readLines(paste0(o,"meta.txt")),"\t"); rbindlist(lapply(mm[lengths(mm)>=4],function(p) data.table(p[1],p[2],p[3],p[4],paste(p[-(1:4)],collapse=" "))))}; setnames(meta,1:5,c("y","v","cls","lab","vl"))
lab<-function(y,v){s<-meta[y==as.integer(..y)&v==..v]; NULL}
getlab<-function(yy,vv){s<-meta$vl[meta$y==yy&meta$v==vv]; if(!length(s)||s=="") return(list()); p<-strsplit(s,"; (?=-?[0-9]+=)",perl=TRUE)[[1]]; k<-sub("=.*","",p); setNames(as.list(sub("^[^=]*=","",p)),k)}
tab<-function(v,ll,skip=NULL){t<-table(v); t<-t[!names(t)%in%skip]; if(!length(t)) return(""); paste0(names(t),"[",sapply(names(t),function(k) if(is.null(ll[[k]])) "?" else substr(ll[[k]],1,45)),"]=",t,collapse="; ")}
rows<-list()
# unit universe: CES-list units + returns units
cu<-unique(M[,.(year,office,state,district)]); 
ru<-unique(C[,.(year=as.integer(year),office,state,district,seat)])
hasmain<-ru[,.(m=any(seat=="main"),s=any(seat!="main")),.(year,office,state,district)]
units<-list()
for(i in seq_len(nrow(hasmain))){h<-hasmain[i]
 if(h$office=="SENATE"&&h$m&&h$s){ units[[length(units)+1]]<-data.table(h[,.(year,office,state,district)],seat="main"); units[[length(units)+1]]<-data.table(h[,.(year,office,state,district)],seat="special_concurrent")
 } else units[[length(units)+1]]<-data.table(h[,.(year,office,state,district)],seat=if(h$m) "main" else "special_concurrent")}
U<-rbindlist(units)
ex<-cu[!paste(year,sub("2$","",office),state,district)%in%paste(U$year,U$office,U$state,U$district)]
U<-rbind(U,data.table(ex[,.(year,office=sub("2$","",office),state,district)],seat="no_returns"))
U<-unique(U)
# seat assignment for senate items
sm<-unique(M[office%in%c("SENATE","SENATE2"),.(year,item=office,state,seat)])
for(i in seq_len(nrow(U))){u<-U[i]; y<-as.character(u$year); gen<-u$office%in%c("AG","SOS")&u$year<2018&!(u$year==2008)
 noitem<-u$office%in%c("AG","SOS")&u$year==2008
 item<-u$office
 if(u$office=="SENATE"){ cs<-sm[year==u$year&state==u$state]; it<-cs[seat==u$seat]$item; if(length(it)) item<-it[1] else { # same people for both seats?
    item<-if(nrow(cs)==1) cs$item[1] else NA } }
 r<-if(u$seat=="no_returns") C[0] else C[year==u$year&office==u$office&state==u$state&((is.na(district)&is.na(u$district))|district%in%u$district)&seat==u$seat]
 same_both<-u$office=="SENATE"&&u$seat!="no_returns"&&!is.na(item)&&!(nrow(sm[year==u$year&state==u$state&seat==u$seat])>0)
 a<-if(noitem||is.na(item)) A[0] else A[year==u$year&office==item&state==u$state&((is.na(district)&is.na(u$district))|district%in%u$district)]
 l<-if(gen||noitem||is.na(item)) M[0] else copy(M[year==u$year&office==item&state==u$state&((is.na(district)&is.na(u$district))|district%in%u$district)])
 if(same_both&&nrow(l)){ # rematch pids by last-name identity in other seat
   l[,pid:=r$pid[match(stri_trans_tolower(cand),stri_trans_tolower(r$candidate))]]
   # names may be formatted alike; else by first token
   for(j in which(is.na(l$pid))) {k<-which(sub(",.*","",r$candidate)==sub(",.*","",l$cand[j])); if(length(k)) {set(l,j,"pid",r$pid[k[1]])}}; l[is.na(pid),lv:="D"] }
 vv<-if(!noitem&&!is.na(item)) sp[[y]]$off[[item]]$vote else NA; ll<-if(!is.na(vv)) getlab(u$year,vv) else list()
 # fallback label maps are in meta; chosen per candidate
 chose<-function(code,pty){ if(u$year==2006){ k<-c("Democrat"=1,"Republican"=2)[pty]; if(is.na(k)) k<-if(grepl("LIEBERMAN",toupper(pty))) 6 else NA; if(is.na(k)) return(NA); sum(a$vote%in%k)} else sum(a$vote%in%code)}
 kl<-unique(l[,.(key,n)])[order(-n)]
 cl<-if(nrow(l)) paste(sapply(seq_len(nrow(kl)),function(j){z<-l[key==kl$key[j]]; ak<-a[key==kl$key[j]]
   paste0("{n=",kl$n[j],"} ",paste0("s",z$slot,"/c",ifelse(is.na(z$code),"-",z$code)," ",z$name," (",ifelse(z$party=="","blank",z$party),")",sapply(seq_len(nrow(z)),function(q){ if(u$year==2006){k<-c("Democrat"=1,"Republican"=2)[z$party[q]]; if(is.na(k)) " chose=see_codes" else paste0(" chose=",sum(ak$vote%in%k))} else paste0(" chose=",sum(ak$vote%in%z$code[q]))}),collapse=" | "))}),collapse=" || ") else if(gen) "GENERIC: Democratic candidate / Republican candidate / Other candidate (no names released)" else ""
 nb<-sum(a$key==""); if(nrow(l)&&nb>0) cl<-paste0(cl," || {n=",nb,"} names blank, votes=",sum(a$key==""&!is.na(a$vote)))
 cc<-if(u$year==2006&&!gen) (if(u$office=="SENATE") c(1,2,6,7,8,9) else c(1,2,6,7,8)) else if(gen) (if(u$year==2006) c(2,3,4) else 1:3) else unique(l$code)
 nch<-sum(a$vote%in%cc)
 r<-r[order(-votes)]
 rl<-paste0(r$candidate," (",r$parties,") ",sprintf("%.2f%%",100*r$share),ifelse(r$writein|r$junk," [write-in/misc]",""),collapse="; "); if(!nrow(r)) rl<-"NO RETURNS ROWS"
 real<-r[!junk&votes>0]
 off<-unique(na.omit(l[lv!="D"]$pid)); mis<-real[!pid%in%off]
 bad<-unique(l[lv=="D",.(name,party,cp)]); bad<-bad[,.SD]
 misM<-mis[grepl("DEM|REP",parties)]; 
 ptyin<-function(p) any(grepl(p,real[!writein|share>.05]$parties)); offp<-function(p) any(l[lv!="D"]$cp==p)
 types<-c(); note<-c()
 if(gen){ d<-ptyin("DEM");rr<-ptyin("REP"); if(!d) note<-c(note,"generic D option offered; no D in returns"); if(!rr) note<-c(note,"generic R option offered; no R in returns") ; types<-"none"}
 else if(noitem){types<-"no_list_shown";note<-"2008 survey has no AG/SoS vote item"}
 else if(!nrow(l)) {types<-"no_list_shown"; note<-paste0("name variables blank for all ",nrow(a)," respondents; ",sum(!is.na(a$vote))," have a vote code")}
 else {
  for(p in c("D","R")) { P<-c(D="DEM",R="REP")[p]; b<-bad[cp==p]; if(nrow(b)) { if(ptyin(P)){ t<-if(offp(p)) "extra_same_party_name" else "wrong_person_for_a_party"} else t<-"ces_major_party_name_not_in_returns_and_party_has_nobody"; types<-c(types,t)}}
  if(u$seat=="no_returns") note<-c(note,"no rows in returns for this contest")
  if(nrow(misM)) for(p in c("D","R")){P<-c(D="DEM",R="REP")[p]; q<-misM[grepl(P,parties)]; if(!nrow(q)) next
    if(offp(p)) { qq<-q[writein==FALSE]; types<-c(types,if(nrow(qq)) "open_primary_partial_list" else "only_write_in_difference")}
    else if(any(bad$cp==p)) {} else { types<-c(types,if(any(!q$writein|q$share>.05)) "major_party_candidate_not_offered" else "only_write_in_difference")}}
  pm<-l[lv!="D"&((cp=="D"&!grepl("DEM",cpar))|(cp=="R"&!grepl("REP",cpar))|(cp=="O"&grepl("DEM|REP",cpar))|cp=="?")]; pm<-pm[!(u$state=="MISSISSIPPI"&u$office=="SENATE")]; if(nrow(pm)) {types<-c(types,"party_label_wrong");note<-c(note,paste0("party shown '",pm$party,"' for ",pm$name,"; returns ",pm$cpd))}
  if(any(bad$cp=="O")) types<-c(types,"third_party_only")
  mo<-mis[!grepl("DEM|REP",parties)]; if(any(!mo$writein)) types<-c(types,"third_party_only") ; if(any(mo$writein)) types<-c(types,"only_write_in_difference")
  if(any(!l$lv%in%c("A","D"))) types<-c(types,"name_variant_same_person")
  if(!length(types)) types<-"none"
 }
 pr<-c("wrong_person_for_a_party","major_party_candidate_not_offered","extra_same_party_name","ces_major_party_name_not_in_returns_and_party_has_nobody","party_label_wrong","no_list_shown","unclear","open_primary_partial_list","third_party_only","only_write_in_difference","name_variant_same_person","none")
 types<-unique(types); types<-types[order(match(types,pr))]
 big<-mis[!grepl("DEM|REP",parties)&share>=.10&!writein]; if(nrow(big)&&!gen&&nrow(l)) note<-c(note,paste0("non-major candidate >=10% not offered: ",paste0(big$candidate," ",round(100*big$share,1),"%",collapse=", ")))
 rows[[i]]<-data.table(year=u$year,state=u$state,office=u$office,district=u$district,seat=u$seat,ces_item=if(is.na(item)) "" else paste0(item,":",vv),n_post_respondents_in_unit=nrow(a),n_choosing_a_candidate=nch,ces_list=cl,n_distinct_lists=if(nrow(l)) nrow(kl) else 0L,returns_list=rl,
  ces_names_not_in_returns=paste0(bad$name," (",bad$party,")",collapse="; ")[nrow(bad)>0][1],returns_candidates_not_offered=if(gen) NA_character_ else if(nrow(mis)) paste0(mis$candidate," (",mis$parties,") ",sprintf("%.2f%%",100*mis$share),ifelse(mis$writein," w",""),collapse="; ") else NA_character_,
  other_answer_codes=if(nrow(a)) tab(a$vote,ll,as.character(if(u$year==2006||gen) c() else unique(l$code))) else "", nonvoter_item_codes=if(nrow(a)&&any(!is.na(a$nv))) paste(names(table(a$nv)),table(a$nv),sep="=",collapse=" ") else "", other_text=paste(head(unique(a$txt[a$txt!=""&!is.na(a$vote)]),40),collapse=" / "),
  mismatch_type=types[1],all_types=paste(types,collapse="+"),severity_note=paste(unique(note),collapse="; "))
}
X<-rbindlist(rows); saveRDS(X,paste0(o,"X.rds")); print(X[,.N,.(year,mismatch_type)][order(mismatch_type,year)]|>dcast(mismatch_type~year,value.var="N",fill=0))
