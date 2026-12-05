library(haven)
d <- "/Users/jdpruett/Repos/CES Accuracy Analysis/data/CES Data/"
f <- c("2006"="cces_2006_common.dta","2008"="cces_2008_common.dta","2010"="cces_2010_common_validated.dta","2012"="commoncontent2012.dta","2014"="CCES14_Common_Content_Validated.dta","2016"="CCES16_Common_OUTPUT_Feb2018_VV.dta","2018"="cces18_common_vv.dta","2020"="CES20_Common_OUTPUT_vv.dta","2022"="CCES22_Common_OUTPUT_vv_topost.dta","2024"="US_ces_state_other.dta")
out <- "/private/tmp/claude-501/-Users-jdpruett-Repos-CES-Accuracy-Analysis--claude-worktrees-modest-cerf-ed63f3/68b9a438-be2b-4011-b764-09e432a4190d/scratchpad/blind_lists"
con <- file(file.path(out,"meta.txt"),"w")
for(y in names(f)){ x <- read_dta(paste0(d,f[[y]]), n_max=0)
 for(v in names(x)){ l<-attr(x[[v]],"label"); vl<-attr(x[[v]],"labels")
  writeLines(paste(y,v,class(x[[v]])[1],if(is.null(l))"" else l, if(is.null(vl))"" else substr(paste(vl,names(vl),sep="=",collapse="; "),1,1500),sep="\t"),con)}}
close(con)
