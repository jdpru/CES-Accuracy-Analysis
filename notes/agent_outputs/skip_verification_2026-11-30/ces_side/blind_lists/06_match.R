suppressMessages({library(data.table);library(stringdist);library(stringi)})
o <- "/private/tmp/claude-501/-Users-jdpruett-Repos-CES-Accuracy-Analysis--claude-worktrees-modest-cerf-ed63f3/68b9a438-be2b-4011-b764-09e432a4190d/scratchpad/blind_lists/"
A<-readRDS(paste0(o,"resp.rds")); C<-readRDS(paste0(o,"returns.rds"))
C[,district:=as.integer(district)]
suf<-c("jr","sr","ii","iii","iv","md","dr","phd","mr","mrs","ms","esq","v")
nz<-function(s){s<-stri_trans_general(s,"Latin-ASCII");s<-tolower(s);s<-gsub("['`’]","",s);s<-gsub("[^a-z, ]"," ",s);trimws(gsub(" +"," ",s))}
toks<-function(s){t<-strsplit(gsub(",","",s)," ")[[1]];t[!t%in%c(suf,"")]}
lastp<-function(raw){s<-nz(raw); if(grepl(",",s)){a<-strsplit(s,",")[[1]]; a<-trimws(a); if(length(a)>1 && !(all(strsplit(a[2]," ")[[1]] %in% suf))){l<-toks(a[1]);f<-toks(paste(a[-1],collapse=" "));return(list(last=l,first=f))} else s<-paste(a,collapse=" ")}
 t<-toks(s); if(length(t)==0) return(list(last="",first="")); list(last=t[length(t)],first=if(length(t)>1) t[-length(t)] else character(0), all=t)}
nick<-list(c("robert","bob","bobby","rob","robbie"),c("william","bill","billy","will","willie"),c("richard","dick","rick","rich","ricky"),c("james","jim","jimmy","jamie","jay"),c("john","jack","johnny","jon"),c("charles","charlie","chuck","charley","chas"),c("thomas","tom","tommy","thom"),c("michael","mike","mick","mickey"),c("joseph","joe","joey"),c("daniel","dan","danny"),c("david","dave"),c("edward","ed","eddie","ted","eddy"),c("stephen","steve","steven"),c("kenneth","ken","kenny"),c("donald","don","donnie"),c("ronald","ron","ronnie"),c("gregory","greg"),c("jeffrey","jeff","geoff"),c("gerald","jerry","gerry","jerrold"),c("patrick","pat","patricia","patty","patsy","pam"),c("elizabeth","liz","betsy","beth","betty","lisa"),c("katherine","kathy","kate","catherine","cathy","katie","kay","kathleen"),c("christopher","chris","christine","christina","kris"),c("deborah","deb","debbie","debra"),c("susan","sue","suzanne"),c("anthony","tony"),c("andrew","andy","drew"),c("benjamin","ben"),c("samuel","sam"),c("timothy","tim"),c("matthew","matt"),c("nicholas","nick"),c("peter","pete"),c("philip","phil","phillip"),c("lawrence","larry"),c("leonard","len","lenny","leo"),c("frederick","fred","freddie"),c("francis","frank"),c("raymond","ray"),c("walter","walt"),c("theodore","ted","teddy","theo"),c("alexander","alex","al"),c("albert","al"),c("alan","allen","al","allan"),c("arthur","art"),c("bernard","bernie"),c("bradley","brad"),c("clifford","cliff"),c("douglas","doug"),c("eugene","gene"),c("jonathan","jon"),c("joshua","josh"),c("louis","lou","louie","luis"),c("margaret","peggy","marge","maggie","meg"),c("melissa","missy"),c("nathaniel","nathan","nate"),c("rebecca","becky"),c("sandra","sandy"),c("stewart","stu","stuart"),c("victoria","vicky","vicki"),c("virginia","ginny"),c("jennifer","jen","jenny"),c("cynthia","cindy"),c("barbara","barb"),c("jacqueline","jackie"),c("zachary","zach","zack"),c("kimberly","kim"),c("mary","marie"),c("rodney","rod"),c("russell","russ"),c("vincent","vince","vinny"),c("martin","marty"),c("marcus","mark","marc"),c("geraldine","gerry"),c("harold","hal","harry","henry","hank"),c("salvatore","sal"),c("dennis","denny"),c("glenn","glen"),c("randall","randy","randolph"),c("wesley","wes"),c("terrence","terry","terri","teresa"),c("gilbert","gil"),c("jesus","chuy"),c("christian","chris"))
fm<-function(a,b){ if(length(a)==0||length(b)==0) return(FALSE); for(p in a) for(q in b){ if(p==q&&nchar(p)>1) return(TRUE); if(nchar(p)>=3&&nchar(q)>=3&&(startsWith(p,q)||startsWith(q,p))) return(TRUE); if(any(sapply(nick,function(n) p%in%n&&q%in%n))) return(TRUE)}
 FALSE}
lev<-function(x,y){ # x CES, y returns -> A/B/C/D
 X<-lastp(x);Y<-lastp(y); ax<-c(X$first,X$last); ay<-c(Y$first,Y$last)
 lm<-any(X$last %in% Y$last)
 if(!lm) lm2<-any(X$last %in% ay & nchar(X$last)>2)|any(Y$last %in% ax & nchar(Y$last)>2) else lm2<-TRUE
 f<-fm(X$first,Y$first)
 ini<-length(X$first)&&length(Y$first)&&substr(X$first[1],1,1)==substr(Y$first[1],1,1)
 if(lm&&f) return("A"); if(lm&&ini) return("B1"); if(lm) return("B2"); if(lm2&&f) return("B3"); 
 jw<-min(stringdist(X$last,Y$last,"jw"))  ; if(jw<0.15&&(f||ini)) return("C1"); if(lm2) return("C3"); if(jw<0.12) return("C2"); 
 if(stringdist(paste(sort(ax),collapse=""),paste(sort(ay),collapse=""),"jw")<0.15) return("C4"); "D"}
pc<-function(p){q<-tolower(p); ifelse(grepl("^dem|democrat|dfl|d-npl",q)&!grepl("democratic-republican",q),"D",ifelse(grepl("republican|^rep$|^gop",q)&!grepl("democratic-republican",q),"R",ifelse(q=="","?","O")))}
# lists
K<-A[office!="AG"|year>=2018][office!="SOS"|year>=2018][key!="",.(n=.N,nvote=sum(!is.na(vote))),.(year,office,state,district,key)]
LL<-K[,{s<-strsplit(key,"|",fixed=TRUE)[[1]]; m<-tstrsplit(s,"~",fixed=TRUE); .(slot=as.integer(m[[1]]),code=as.numeric(m[[2]]),name=m[[3]],party=if(length(m)>=4) ifelse(is.na(m[[4]]),"",m[[4]]) else "")},.(year,office,state,district,key,n,nvote)]
LL[is.na(name),name:=""]
C[,pid:=.I]
# seat assign
getR<-function(y,of,s,d){ if(of %in% c("SENATE","SENATE2")) z<-C[year==y&office=="SENATE"&state==s] else if(of=="HOUSE") z<-C[year==y&office=="HOUSE"&state==s&district==d] else z<-C[year==y&office==of&state==s]; z}
ord<-c("A"=1,"B1"=2,"B3"=3,"C1"=4,"B2"=5,"C3"=6,"C2"=7,"C4"=8,"D"=9)
res<-list()
gr<-unique(LL[,.(year,office,state,district,key)])
for(i in seq_len(nrow(gr))){ g<-gr[i]; l<-LL[g,on=.(year,office,state,district,key)]; r<-getR(g$year,g$office,g$state,g$district)
 if(nrow(r)>0){ if(g$office %in% c("SENATE","SENATE2")&&uniqueN(r$seat)>1){ sc<-sapply(unique(r$seat),function(z) sum(sapply(l$name[l$name!=""],function(nm) min(ord[sapply(r[seat==z]$candidate,function(q) lev(nm,q))])))); r<-r[seat==names(which.min(sc))]
   }
  if(g$office=="HOUSE"&&any(r$seat=="main")) r<-r  }
 l[,`:=`(lv="D",cand=NA_character_,cpar=NA_character_,cpd=NA_character_,csh=NA_real_,cw=NA,pid=NA_integer_,nret=nrow(r),seat=if(nrow(r)) r$seat[1] else NA_character_)]
 if(nrow(r)>0) for(j in seq_len(nrow(l))) if(l$name[j]!=""){ v<-sapply(r$candidate,function(q) lev(l$name[j],q)); oo<-ord[v]
   # tie-break by party agreement then votes
   p<-pc(l$party[j]); pr<-sapply(r$parties,function(q) as.integer(!((p=="D"&grepl("DEM",q))|(p=="R"&grepl("REP",q))|(p=="O"&grepl("OTHER",q)))))
   b<-order(oo,pr,-r$votes)[1]; if(v[b]!="D") {set(l,j,"lv",v[b]);set(l,j,"cand",r$candidate[b]);set(l,j,"cpar",r$parties[b]);set(l,j,"cpd",r$pd[b]);set(l,j,"csh",r$share[b]);set(l,j,"cw",r$writein[b]);set(l,j,"pid",r$pid[b])}}
 res[[i]]<-l }
M<-rbindlist(res); M[,cp:=pc(party)]; saveRDS(M,paste0(o,"M.rds")); saveRDS(C,paste0(o,"C.rds"))
print(M[,.N,lv]); print(M[,.N,.(cp,cpar,lv)][order(cp,cpar)][1:60])
