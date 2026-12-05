suppressMessages(library(data.table)); o <- "/private/tmp/claude-501/-Users-jdpruett-Repos-CES-Accuracy-Analysis--claude-worktrees-modest-cerf-ed63f3/68b9a438-be2b-4011-b764-09e432a4190d/scratchpad/blind_lists/"
X<-readRDS(paste0(o,"X.rds")); z<-X[!mismatch_type%in%c("none","name_variant_same_person","third_party_only","only_write_in_difference")][order(year,office,state,district)]
z<-z[!grepl("2008 survey has no",severity_note)]
for(i in seq_len(nrow(z))) with(z[i],cat("\n#",year,office,state,district,if(seat!="main") seat else "","|",all_types,"| n",n_post_respondents_in_unit,"ch",n_choosing_a_candidate,"\n C:",ces_list,"\n R:",substr(returns_list,1,330),"\n O:",other_answer_codes,"| nv",nonvoter_item_codes,"\n T:",substr(other_text,1,200),"|",severity_note,"\n"))
