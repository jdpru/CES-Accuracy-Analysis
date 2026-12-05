suppressMessages(library(data.table)); o <- "/private/tmp/claude-501/-Users-jdpruett-Repos-CES-Accuracy-Analysis--claude-worktrees-modest-cerf-ed63f3/68b9a438-be2b-4011-b764-09e432a4190d/scratchpad/blind_lists/"
for(y in seq(2006,2024,2)){ x<-readRDS(paste0(o,"x",y,".rds"))
 v<-grep("^(v40(13|14|15|17|18)|v305[468]|V403|v4001|tookpost|CC(1[68]|2[024])?_?(35[5-6].*|360.*|365.*|366.*|367.*|35[1-3].*|390.*|40[389]|41[0-4].*|420.*))$",names(x),value=TRUE)
 for(k in v){ z<-x[[k]]; if(is.numeric(z)) cat(y,k,":",paste(names(table(z,useNA="a")),table(z,useNA="a"),sep="=",collapse=" "),"\n") else cat(y,k,": chr nonblank",sum(!z %in% c("",NA,"__NA__")),"\n")}}
