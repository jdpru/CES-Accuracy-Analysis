with timeout of 60 seconds
tell application "Microsoft Excel"
  set wb to open workbook workbook file name (POSIX file "/Users/jdpruett/Repos/CES Accuracy Analysis/.claude/worktrees/2024-ces-data-validation-d84163/code/CODEBOOK.xlsm" as text)
  set wb to workbook "CODEBOOK.xlsm"
  set nm to name of every worksheet of wb
  set v to value of range "L141" of worksheet "22" of wb
  close wb saving no
end tell
end timeout
return {nm, v}
