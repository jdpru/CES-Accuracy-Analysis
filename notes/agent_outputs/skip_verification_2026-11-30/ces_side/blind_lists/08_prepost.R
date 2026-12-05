suppressMessages(library(data.table)); o <- "/private/tmp/claude-501/-Users-jdpruett-Repos-CES-Accuracy-Analysis--claude-worktrees-modest-cerf-ed63f3/68b9a438-be2b-4011-b764-09e432a4190d/scratchpad/blind_lists/"
sp<-readRDS(paste0(o,"spec.rds")); src<-readLines(paste0(o,"04_lists.R")); eval(parse(text=src[grepl("^(fips|ab|cl|ncd)<?( |<-)",src)]))
A<-readRDS(paste0(o,"resp.rds"))
out<-list()
for(y in names(sp)[-1]){ x<-readRDS(paste0(o,"x",y,".rds")); s<-sp[[y]]; ci<-x[[s$cit]]; x<-x[is.na(ci)|ci!=2]
 pv<-function(v) if(y=="2008") sub("^V6","V5",v) else sub("_post$","",v)
 stv<-if(y=="2008") "V206" else pv(s$st); cdv<-if(y=="2008") "V250" else pv(s$cd)
 st<-unname(fips[as.character(x[[stv]])]); cd<-ncd(x[[cdv]])
 for(of in names(s$off)){q<-s$off[[of]]; if(isTRUE(q$generic)||(of%in%c("AG","SOS"))) next
  key<-rep("",nrow(x)); for(i in seq_along(q$slots)){sl<-q$slots[[i]]; nv<-pv(sl$name); if(!nv%in%names(x)) {cat(y,of,"no pre var",nv,"\n");next}
   nm<-cl(x[[nv]]); pa<-if(!is.null(sl$fixed)) rep(sl$fixed,nrow(x)) else cl(x[[pv(sl$party)]]); p<-ifelse(nm==""&(!is.null(sl$fixed)|pa==""),"",paste0(i,"~",nm,"~",pa)); key<-ifelse(p=="",key,ifelse(key=="",p,paste0(key,"|",p)))}
  d<-data.table(year=as.integer(y),office=of,state=st,district=if(of=="HOUSE") cd else NA_integer_,key)[!is.na(state)]
  pre<-d[,.(npre=.N),.(year,office,state,district,key)]
  po<-A[year==as.integer(y)&office==of]; po[,k2:=gsub("(\\d+)~[^~|]*~([^~|]*)~","\\1~\\2~",key)]
  po<-po[,.(npost=.N),.(year,office,state,district,k2)]
  m<-merge(pre,po,by.x=c("year","office","state","district","key"),by.y=c("year","office","state","district","k2"),all=TRUE)
  m[,`:=`(anypre=sum(npre,na.rm=TRUE),anypost=sum(npost,na.rm=TRUE)),.(year,office,state,district)]
  out[[paste(y,of)]]<-m[is.na(npre)|is.na(npost)][anypre>0&anypost>0]
 }}
P<-rbindlist(out); fwrite(P,paste0(o,"pre_post_list_differences.csv")); print(P[,.N,.(year,office)])
# print compact
u<-unique(P[,.(year,office,state,district)]); for(i in seq_len(nrow(u))){z<-P[u[i],on=.(year,office,state,district)]; cat(u$year[i],u$office[i],u$state[i],u$district[i],"\n"); for(j in seq_len(nrow(z))) cat("    pre",z$npre[j],"post",z$npost[j],":",z$key[j],"\n")}
