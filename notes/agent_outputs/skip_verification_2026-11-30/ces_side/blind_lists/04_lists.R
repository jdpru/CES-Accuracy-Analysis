suppressMessages({library(data.table);library(readxl);library(stringdist);library(stringi)})
o <- "/private/tmp/claude-501/-Users-jdpruett-Repos-CES-Accuracy-Analysis--claude-worktrees-modest-cerf-ed63f3/68b9a438-be2b-4011-b764-09e432a4190d/scratchpad/blind_lists/"
fips <- c("1"="ALABAMA","2"="ALASKA","4"="ARIZONA","5"="ARKANSAS","6"="CALIFORNIA","8"="COLORADO","9"="CONNECTICUT","10"="DELAWARE","11"="DISTRICT OF COLUMBIA","12"="FLORIDA","13"="GEORGIA","15"="HAWAII","16"="IDAHO","17"="ILLINOIS","18"="INDIANA","19"="IOWA","20"="KANSAS","21"="KENTUCKY","22"="LOUISIANA","23"="MAINE","24"="MARYLAND","25"="MASSACHUSETTS","26"="MICHIGAN","27"="MINNESOTA","28"="MISSISSIPPI","29"="MISSOURI","30"="MONTANA","31"="NEBRASKA","32"="NEVADA","33"="NEW HAMPSHIRE","34"="NEW JERSEY","35"="NEW MEXICO","36"="NEW YORK","37"="NORTH CAROLINA","38"="NORTH DAKOTA","39"="OHIO","40"="OKLAHOMA","41"="OREGON","42"="PENNSYLVANIA","44"="RHODE ISLAND","45"="SOUTH CAROLINA","46"="SOUTH DAKOTA","47"="TENNESSEE","48"="TEXAS","49"="UTAH","50"="VERMONT","51"="VIRGINIA","53"="WASHINGTON","54"="WEST VIRGINIA","55"="WISCONSIN","56"="WYOMING")
ab <- setNames(toupper(c(state.name,"District of Columbia")),c(state.abb,"DC"))
cl <- function(z){ z<-as.character(z); z<-trimws(z); z[z %in% c("__NA__","NA","-9","-8","998","999")]<-""; z[is.na(z)]<-""; z}
ncd <- function(x){k<-suppressWarnings(as.integer(as.character(x)));k[!is.na(k)&k<0]<-NA;k[!is.na(k)&k==0]<-1L;k}
S <- function(code,name,party=NULL,fixed=NULL) list(code=code,name=name,party=party,fixed=fixed)
P <- function(pre,n,codes,suf="_post") lapply(seq_len(n),function(i) S(codes[i],paste0(pre,"Cand",i,"Name",suf),paste0(pre,"Cand",i,"Party",suf)))
P2<- function(n,codes) lapply(seq_len(n),function(i) S(codes[i],paste0("SenCand",i,"Name2_post"),paste0("SenCand",i,"Party2_post")))
spec <- list(
"2006"=list(id="v1000",st="v1002",cd="v1003",cit="v3086",off=list(
  HOUSE=list(vote="v4015",nv=NULL,early=NULL,slots=list(S(NA,"v5001","v5002"),S(NA,"v5003","v5004"))),
  SENATE=list(vote="v4014",slots=list(S(NA,"v5005","v5006"),S(NA,"v5007","v5008"))),
  GOVERNOR=list(vote="v4013",slots=list(S(NA,"v5009","v5010"),S(NA,"v5011","v5012"))),
  AG=list(vote="v4017",generic=TRUE),SOS=list(vote="v4018",generic=TRUE))),
"2008"=list(id="V100",st="V259",cd="V264",cit="CC332",off=list(
  HOUSE=list(vote="CC412",slots=list(S(1,"V618",NULL,"Democratic"),S(2,"V619",NULL,"Republican"),S(3,"V620","V633"),S(3,"V621","V634"))),
  SENATE=list(vote="CC411",slots=list(S(1,"V653",NULL,"Democratic"),S(2,"V655",NULL,"Republican"),S(3,"V657","V672"))),
  SENATE2=list(vote="CC411b",slots=list(S(1,"V654",NULL,"Democratic"),S(2,"V656",NULL,"Republican"))),
  GOVERNOR=list(vote="CC413",slots=list(S(1,"V601",NULL,"Democratic"),S(2,"V602",NULL,"Republican"),S(3,"V603","V612"))))),
"2010"=list(id="V100",st="V206_post",cd="V276_post",cit="V263",off=list(
  HOUSE=list(vote="CC412",nv="CC412_nv",txt="CC412_t",slots=list(S(1,"V533_post",NULL,"Democratic"),S(2,"V536_post",NULL,"Republican"),S(3,"V539_post","V542_post"),S(4,"V545_post","V546_post"))),
  SENATE=list(vote="CC410a",nv="CC410a_nv",txt="CC410a_t",slots=list(S(1,"V548_post",NULL,"Democratic"),S(2,"V551_post",NULL,"Republican"),S(3,"V554_post","V556_post"))),
  SENATE2=list(vote="CC410b",nv="CC410b_nv",txt="CC410b_t",slots=list(S(1,"V558_post",NULL,"Democratic"),S(2,"V561_post",NULL,"Republican"))),
  GOVERNOR=list(vote="CC411",nv="CC411_nv",txt="CC411_t",slots=list(S(1,"V564_post",NULL,"Democratic"),S(2,"V567_post",NULL,"Republican"),S(3,"V570_post","V572_post"),S(4,"V574_post","V576_post"))),
  AG=list(vote="CC413a",generic=TRUE),SOS=list(vote="CC413b",generic=TRUE))),
"2012"=list(id="V101",st="inputstate_post",cd="cdid113_post",cit="immstat",off=list(
  HOUSE=list(vote="CC412",nv="CC412_nv",txt="CC412_t",early="CC390",slots=P("House",3,1:3)),
  SENATE=list(vote="CC410b",nv="CC410b_nv",txt="CC410b_t",early="CC355",slots=P("Sen",3,1:3)),
  GOVERNOR=list(vote="CC411",nv="CC411_nv",txt="CC411_t",early="CC356",slots=P("Gov",2,1:2)),
  AG=list(vote="CC413a",generic=TRUE),SOS=list(vote="CC413b",generic=TRUE))),
"2014"=list(id="V101",st="inputstate_post",cd="cdid_post",cit="immstat",off=list(
  HOUSE=list(vote="CC412",nv="CC412_nv",txt="CC412_t",early="CC360x",slots=P("House",3,1:3)),
  SENATE=list(vote="CC410b",nv="CC410b_nv",txt="CC410b_t",early="CC355x",slots=P("Sen",3,1:3)),
  SENATE2=list(vote="CC410bx",nv="CC410c_nv",txt="CC410bx_t",early="CC355bx",slots=P2(3,1:3)),
  GOVERNOR=list(vote="CC411",nv="CC411_nv",txt="CC411_t",early="CC356x",slots=P("Gov",2,1:2)),
  AG=list(vote="CC413a",generic=TRUE),SOS=list(vote="CC413b",generic=TRUE))),
"2016"=list(id="V101",st="inputstate_post",cd="cdid115_post",cit="immstat",off=list(
  HOUSE=list(vote="CC16_412",nv="CC16_412_nv",txt="CC16_412_t",early="CC16_367x",slots=P("House",11,c(1:4,10:16))),
  SENATE=list(vote="CC16_410b",nv="CC16_410b_nv",txt="CC16_410b_t",early="CC16_365x",slots=P("Sen",4,c(1:3,8))),
  GOVERNOR=list(vote="CC16_411",nv="CC16_411_nv",txt="CC16_411_t",early="CC16_366x",slots=P("Gov",3,1:3)),
  AG=list(vote="CC16_413a",generic=TRUE),SOS=list(vote="CC16_413b",generic=TRUE))),
"2018"=list(id="caseid",st="inputstate_post",cd="cdid116_post",cit="immstat",off=list(
  HOUSE=list(vote="CC18_412",nv="CC18_412_nv",txt="CC18_412_t",early="CC18_353x",slots=P("House",7,c(1:4,10:12))),
  SENATE=list(vote="CC18_410b",nv="CC18_410b_nv",txt="CC18_410b_t",early="CC18_351x",slots=P("Sen",3,1:3)),
  SENATE2=list(vote="CC18_410bx",nv="CC18_410c_nv",txt="CC18_410bx_t",early="CC18_351bx",slots=P2(3,1:3)),
  GOVERNOR=list(vote="CC18_411",nv="CC18_411_nv",txt="CC18_411_t",early="CC18_352x",slots=P("Gov",3,1:3)),
  AG=list(vote="CC18_420a",txt="CC18_420a_t",slots=P("Att",2,1:2,"")),SOS=list(vote="CC18_420b",txt="CC18_420b_t",slots=P("Sec",2,1:2,"")))),
"2020"=list(id="caseid",st="inputstate_post",cd="cdid116_post",cit="immstat",off=list(
  HOUSE=list(vote="CC20_412",nv="CC20_412_nv",txt="CC20_412_t",early="CC20_367_voted",slots=P("House",9,1:9)),
  SENATE=list(vote="CC20_411",nv="CC20_411_nv",txt="CC20_411_t",early="CC20_365_voted",slots=P("Sen",2,1:2)),
  SENATE2=list(vote="CC20_411b",nv="CC20_411b_nv",txt="CC20_411b_t",early="CC20_365b_voted",slots=P2(6,1:6)),
  GOVERNOR=list(vote="CC20_413",nv="CC20_413_nv",txt="CC20_413_t",early="CC20_366_voted",slots=P("Gov",2,1:2)),
  AG=list(vote="CC20_414a",txt="CC20_414a_t",slots=P("Att",3,1:3,"")),SOS=list(vote="CC20_414b",txt="CC20_414b_t",slots=P("Sec",3,1:3,"")))),
"2022"=list(id="caseid",st="inputstate_post",cd="cdid118_post",cit="immstat",off=list(
  HOUSE=list(vote="CC22_412",nv="CC22_412_nv",txt="CC22_412_t",early="CC22_367_voted",slots=P("House",8,1:8)),
  SENATE=list(vote="CC22_411",nv="CC22_411_nv",txt="CC22_411_t",early="CC22_365_voted",slots=P("Sen",4,1:4)),
  SENATE2=list(vote="CC22_411b",nv="CC22_411b_nv",txt="CC22_411b_t",early="CC22_365b_voted",slots=P2(2,1:2)),
  GOVERNOR=list(vote="CC22_413",nv="CC22_413_nv",txt="CC22_413_t",early="CC22_366_voted",slots=P("Gov",3,1:3)),
  AG=list(vote="CC22_414a",txt="CC22_414a_t",slots=P("Att",3,1:3,"")),SOS=list(vote="CC22_414b",txt="CC22_414b_t",slots=P("Sec",3,1:3,"")))),
"2024"=list(id="caseid",st="inputstate_post",cd="cdid119_post",cit="immstat",off=list(
  HOUSE=list(vote="CC24_412",nv="CC24_412_nv",txt="CC24_412_t",early="CC24_367_voted",slots=P("House",5,1:5)),
  SENATE=list(vote="CC24_411",nv="CC24_411_nv",txt="CC24_411_t",early="CC24_365_voted",slots=P("Sen",3,1:3)),
  SENATE2=list(vote="CC24_411b",nv="CC24_411b_nv",txt="CC24_411b_t",early="CC24_365b_voted",slots=P2(2,1:2)),
  GOVERNOR=list(vote="CC24_413",nv="CC24_413_nv",txt="CC24_413_t",early="CC24_366_voted",slots=P("Gov",3,1:3)),
  AG=list(vote="CC24_414a",txt="CC24_414a_t",slots=P("Att",3,1:3,"")),SOS=list(vote="CC24_414b",txt="CC24_414b_t",slots=P("Sec",3,1:3,""))))
)
saveRDS(spec,paste0(o,"spec.rds"))
L<-list(); D<-list(); chk<-list()
for(y in names(spec)){ sp<-spec[[y]]; x<-readRDS(paste0(o,"x",y,".rds")); 
 ncit <- x[[sp$cit]]; x<-x[is.na(ncit)|ncit!=2]
 st <- if(y=="2006") ab[x[[sp$st]]] else fips[as.character(x[[sp$st]])]
 cd <- ncd(x[[sp$cd]])
 inpost <- !is.na(st); if(y=="2006") inpost<-inpost & (x$v4001==1 | (x$v4001==0 & (!is.na(x$v4015)|!is.na(x$v4014)|!is.na(x$v4013)|!is.na(x$v4004))))
 for(of in names(sp$off)){ q<-sp$off[[of]]; g<-isTRUE(q$generic)
  dt<-data.table(id=x[[sp$id]],state=unname(st),district=if(of=="HOUSE") cd else NA_integer_)
  dt[,vote:=as.numeric(x[[q$vote]])]
  for(k in c("nv","early")) dt[[k]]<- if(!is.null(q[[k]])) as.numeric(x[[q[[k]]]]) else NA_real_
  dt[,txt:= if(!is.null(q$txt)&& q$txt %in% names(x)) cl(x[[q$txt]]) else ""]
  if(!g){ key<-rep("",nrow(x)); 
   for(i in seq_along(q$slots)){ s<-q$slots[[i]]; stopifnot(s$name %in% names(x)); nm<-cl(x[[s$name]])
    pa<- if(!is.null(s$fixed)) rep(s$fixed,nrow(x)) else cl(x[[s$party]])
    if(y=="2006") pa<-c("1"="Democrat","2"="Republican","3"="Independent")[pa]; pa[is.na(pa)]<-""
    p<-ifelse(nm=="" & (!is.null(s$fixed)|pa==""),"",paste0(i,"~",ifelse(is.na(s$code),"",s$code),"~",nm,"~",pa))
    key<-ifelse(p=="",key,ifelse(key=="",p,paste0(key,"|",p)))}
   dt[,key:=key]
  } else dt[,key:="GENERIC"]
  dt<-dt[inpost]; dt[,`:=`(year=as.integer(y),office=of)]
  D[[paste(y,of)]]<-dt
 }}
A<-rbindlist(D,use.names=TRUE); saveRDS(A,paste0(o,"resp.rds"))
print(A[,.(n=.N,lists=uniqueN(key),blank=sum(key=="")),.(year,office)])
# early vs post
print(A[!is.na(early),.(early=.N,alsoPost=sum(!is.na(vote))),.(year,office)])
