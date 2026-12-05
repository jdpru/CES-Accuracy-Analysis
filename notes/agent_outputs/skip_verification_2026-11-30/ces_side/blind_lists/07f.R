suppressMessages({library(data.table);library(stringi)}); o <- "/private/tmp/claude-501/-Users-jdpruett-Repos-CES-Accuracy-Analysis--claude-worktrees-modest-cerf-ed63f3/68b9a438-be2b-4011-b764-09e432a4190d/scratchpad/blind_lists/"
M<-readRDS(paste0(o,"M.rds")); C<-readRDS(paste0(o,"C.rds")); A<-readRDS(paste0(o,"resp.rds"))
cat("== other cands >=8% not offered\n")
terr<-c("GUAM","AMERICAN SAMOA","PUERTO RICO","VIRGIN ISLANDS","NORTHERN MARIANA ISLANDS")
z<-C[share>=.08&!grepl("DEM|REP",parties)&!pid%in%M$pid&!state%in%terr&!(office%in%c("AG","SOS")&year<2018)]
for(i in seq_len(nrow(z))) with(z[i],cat(year,office,state,district,seat,candidate,parties,pd,round(share,3),writein,"\n"))
cat("== vote codes pointing at unnamed slot\n")
sp<-readRDS(paste0(o,"spec.rds"))
K<-A[!is.na(vote)&key!="GENERIC"&year>2006]
K[,codes:=lapply(strsplit(key,"|",fixed=TRUE),function(s) as.numeric(sub("^[^~]*~([^~]*)~.*","\\1",s)))]
cand<-lapply(names(sp),function(y) sapply(names(sp[[y]]$off),function(of) list(unique(sapply(sp[[y]]$off[[of]]$slots,function(s) s$code)))));names(cand)<-names(sp)
K[,hit:=mapply(function(v,cs,y,of){cc<-unlist(cand[[as.character(y)]][[of]]); (v%in%cc)&&!(v%in%cs)},vote,codes,year,office)]
print(K[hit==TRUE,.N,.(year,office,state,district,vote,key)][order(year,office,state)],nrows=200)
cat("== blank key with votes\n"); print(A[key==""&!is.na(vote),.N,.(year,office,state,district,vote)][order(year,office,state)],nrows=300)
cat("== blank key n for contests\n")
b<-A[,.(n=.N,blank=sum(key==""),blank_v=sum(key==""&!is.na(vote))),.(year,office,state,district)][blank>0&blank<n]; print(b)
