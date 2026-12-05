suppressMessages({library(data.table);library(readr);library(stringdist)}); o <- "/private/tmp/claude-501/-Users-jdpruett-Repos-CES-Accuracy-Analysis--claude-worktrees-modest-cerf-ed63f3/68b9a438-be2b-4011-b764-09e432a4190d/scratchpad/blind_lists/"
f<-as.data.table(suppressWarnings(read_csv("data/misc./2008 CCES Election File (House and Senate).csv",show_col_types=FALSE,col_types=cols(.default="c"))))
A<-readRDS(paste0(o,"resp.rds")); M<-readRDS(paste0(o,"M.rds"))[year==2008]
print(f[State=="IA"&Election=="H"]); print(f[State%in%c("LA")])
src<-readLines(paste0(o,"04_lists.R")); eval(parse(text=src[grepl("^(fips)<?( |<-)",src)]))
f[,st:=unname(fips[as.character(as.integer(`State FIPS Code`))])]; f[,d:=pmax(1L,as.integer(District))]
nz<-function(s) tolower(gsub("[^A-Za-z]","",s)); ok<-function(a,b) {a<-tolower(gsub("[,.\"]","",a));b<-tolower(gsub("[,.\"]","",b)); any(setdiff(strsplit(a," ")[[1]],c("jr","sr","ii","iii"))[nchar(setdiff(strsplit(a," ")[[1]],c("jr","sr","ii","iii")))>2] %in% strsplit(b," ")[[1]])}
for(el in c("H","S")) for(sl in 1:3){ col<-c("Democrat Name","Republican Name","Other Name")[sl]
 g<-f[Election==el]; for(i in seq_len(nrow(g))){ z<-if(el=="H") M[office=="HOUSE"&state==g$st[i]&district==g$d[i]&slot==sl] else M[office%in%c("SENATE","SENATE2")&state==g$st[i]&slot==sl]
  a<-g[[col]][i]; a<-ifelse(is.na(a)|trimws(a)%in%c("NA",""),"",trimws(a)); b<-unique(z$name); b<-if(length(b)) paste(b,collapse=" / ") else ""
  if((a==""&b=="")) next; if(a==""||b==""||!ok(a,b)) cat(el,g$State[i],g$District[i],col,"| file:",a,"| dta:",b,"\n")}}
