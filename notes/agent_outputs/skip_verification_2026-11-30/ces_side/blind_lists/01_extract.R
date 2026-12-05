suppressMessages({library(haven);library(data.table)})
d <- "/Users/jdpruett/Repos/CES Accuracy Analysis/data/CES Data/"
f <- c("2006"="cces_2006_common.dta","2008"="cces_2008_common.dta","2010"="cces_2010_common_validated.dta","2012"="commoncontent2012.dta","2014"="CCES14_Common_Content_Validated.dta","2016"="CCES16_Common_OUTPUT_Feb2018_VV.dta","2018"="cces18_common_vv.dta","2020"="CES20_Common_OUTPUT_vv.dta","2022"="CCES22_Common_OUTPUT_vv_topost.dta","2024"="US_ces_state_other.dta")
out <- "/private/tmp/claude-501/-Users-jdpruett-Repos-CES-Accuracy-Analysis--claude-worktrees-modest-cerf-ed63f3/68b9a438-be2b-4011-b764-09e432a4190d/scratchpad/blind_lists/"
pats <- list(
 "2006"="^(v1000|v1002|v1003|v1004|v3086|v4001|v4004|v4006|v305[4-9]|v401[3-8]|v50(0[1-9]|1[0-9]|20)|v504[4-7]|vote06turn)$",
 "2008"="^(V100|V206|V250|V251|V259|V264|V265|CC332|CC403|CC405|CC32[0-9].*|CC411|CC411b|CC412|CC413|CC33[0-9].*|V(50[1-9]|51[0-9]|52[0-9]|53[0-9]|540|55[1-9]|57[0-9]|565|569|556|551|552)|V(60[1-9]|61[0-9]|62[0-9]|63[0-9]|640|65[1-9]|67[0-9]|665|669)|V4.*|V300|V301)$",
 "2010"="^(V100|V206|V206_post|V276|V276_post|V263|V403|CC35[4-9].*|CC39.*|CC41[0-3].*|V(50[1-6]|513|521|529|533|536|539|54[0-2]|545|546|548|551|554|556|558|561|564|567|570|572|574|576|58[0-9]|59[0-9]|60[0-7])(_post)?)$",
 "2012"="^(V101|immstat|inputstate.*|cdid.*|tookpost|CC35[4-6].*|CC390.*|CC40[1-3]|CC41[0-3].*|(Gov|Sen|House)Cand.*|Current.*|lookupzip.*|CC412.*|.*eleccode.*)$",
 "2014"="^(V101|immstat|inputstate.*|cdid.*|tookpost|CC35[4-6].*|CC360.*|CC40[1-3]|CC41[0-3].*|(Gov|Sen|House)Cand.*|Current.*|lookupzip.*)$",
 "2016"="^(V101|immstat|inputstate.*|cdid.*|tookpost|CC16_36[4-7].*|CC16_41[0-3].*|(Gov|Sen|House)Cand.*|Current.*|lookupzip.*)$",
 "2018"="^(caseid|immstat|inputstate.*|cdid.*|tookpost|CC18_35[0-3].*|CC18_40[89].*|CC18_41[0-3].*|CC18_420.*|(Gov|Sen|House|Att|Sec)Cand.*|Current.*|lookupzip.*)$",
 "2020"="^(caseid|immstat|inputstate.*|cdid.*|tookpost|CC20_36[4-7].*|CC20_41[0-5].*|(Gov|Sen|House|Att|Sec)Cand.*|Current.*|lookupzip.*)$",
 "2022"="^(caseid|immstat|inputstate.*|cdid.*|tookpost|CC22_36[4-7].*|CC22_41[0-5].*|(Gov|Sen|House|Att|Sec)Cand.*|Current.*|lookupzip.*)$",
 "2024"="^(caseid|immstat|inputstate.*|cdid.*|tookpost|CC24_36[4-7].*|CC24_41[0-5].*|(Gov|Sen|House|Att|Sec)Cand.*|Current.*|lookupzip.*)$")
for(y in names(f)){
  nm <- names(read_dta(paste0(d,f[[y]]),n_max=0))
  keep <- nm[grepl(pats[[y]],nm)]
  x <- read_dta(paste0(d,f[[y]]), col_select=all_of(keep))
  x <- as.data.table(lapply(x,function(v) if(is.character(v)) v else as.numeric(v)))
  saveRDS(x,paste0(out,"x",y,".rds")); cat(y,dim(x),"\n")
}
