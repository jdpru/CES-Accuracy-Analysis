"""CES vote items, 2006-2024: which variable, which code means what, and which
variables hold the candidate name and party shown for each code.
Codes follow the value labels in the .dta files and code/CODEBOOK.xlsm."""
CES_DIR = "/Users/jdpruett/Repos/CES Accuracy Analysis/data/CES Data/"   # gitignored; main checkout only
FILES = {2006:"cces_2006_common.dta",2008:"cces_2008_common.dta",2010:"cces_2010_common_validated.dta",
 2012:"commoncontent2012.dta",2014:"CCES14_Common_Content_Validated.dta",2016:"CCES16_Common_OUTPUT_Feb2018_VV.dta",
 2018:"cces18_common_vv.dta",2020:"CES20_Common_OUTPUT_vv.dta",2022:"CCES22_Common_OUTPUT_vv_topost.dta",2024:"US_ces_state_other.dta"}
STATE = {2006:"v1002",2008:"V259",2010:"V206_post"}            # else inputstate_post
CITIZEN = {2006:"v3086",2008:"CC332",2010:"V263"}              # else immstat; code 2 = not a citizen, dropped by the analysis
CD = {2006:"v1003",2008:"V264",2010:"V276_post",2012:"cdid113_post",2014:"cdid_post",2016:"cdid115_post",
      2018:"cdid116_post",2020:"cdid116_post",2022:"cdid118_post",2024:"cdid119_post"}
WEIGHT = None
D,R,O = "Democratic candidate","Republican candidate","Other candidate"
def slots(prefix, codes, post=True):
    s = "_post" if post else ""
    return {c:(f"{prefix}Cand{i}Name{s}", f"{prefix}Cand{i}Party{s}") for i,c in enumerate(codes,1)}
# item = dict(var, slots={code:(name_var, party_var_or_constant)}, generic={code:text}, other=[codes], not_voted, not_sure, no_race, not_vote_any)
def generic(var, d=1, r=2, o=3, nv=4, ns=None, nr=5):
    return dict(var=var, slots={}, generic={d:D, r:R, o:O}, other=[], nv=[nv], ns=[ns] if ns else [], nr=[nr] if nr else [])
def named(var, sl, other, nv, ns):
    return dict(var=var, slots=sl, generic={}, other=other, nv=nv, ns=ns, nr=[])
ITEMS = {}
# 2006: party options; respondents were also given names for House/Senate/Governor (v50xx) alongside the party.
ITEMS[2006] = {
 "US House": named("v4015",{1:("v5001","v5002"),2:("v5003","v5004")},[6,7],[3,4],[5]),
 "US Senate": named("v4014",{1:("v5005","v5006"),2:("v5007","v5008")},[6,7,8,9],[3,4],[5]),
 "Governor": named("v4013",{1:("v5009","v5010"),2:("v5011","v5012")},[6,7],[3,4],[5]),
 "Attorney General": generic("v4017",2,3,4,1,5,None),
 "Secretary of State": generic("v4018",2,3,4,1,5,None),
 "State House": generic("v4020",2,3,4,1,5,None),
 "State Senate": generic("v4021",2,3,4,1,5,None)}
ITEMS[2008] = {
 "US Senate": named("CC411",{1:("US_Senate_Democrat_Name","=Democratic"),2:("US_Senate_Republican_Name","=Republican"),3:("US_Senate_Other_Name","=Other")},[],[4],[5]),
 "US House": named("CC412",{1:("US_House_Democrat_Name","=Democratic"),2:("US_House_Republican_Name","=Republican"),3:("US_House_Other_Name","=Other")},[],[4],[5]),
 "Governor": named("CC413",{1:("V601","=Democratic"),2:("V602","=Republican"),3:("V603","V612")},[],[4],[5]),
 "State House": generic("CC414_1",1,2,3,5,6,None),
 "State Senate": generic("CC414_2",1,2,3,5,6,None)}
ITEMS[2010] = {
 "US Senate": named("CC410a",{1:("V548_post","=Democratic"),2:("V551_post","=Republican"),3:("V554_post","V556_post")},[4],[5,6],[7]),
 "US House": named("CC412",{1:("V533_post","=Democratic"),2:("V536_post","=Republican"),3:("V539_post","=Other"),4:("V545_post","=Other")},[7],[8,9],[10]),
 "Governor": named("CC411",{1:("V564_post","=Democratic"),2:("V567_post","=Republican"),3:("V570_post","V572_post"),4:("V574_post","V576_post")},[7],[8,9],[10])}
ITEMS[2012] = {
 "US Senate": named("CC410b",slots("Sen",[1,2,3]),[4],[5,6],[7]),
 "US House": named("CC412",slots("House",[1,2,3]),[7],[8,9],[10]),
 "Governor": named("CC411",slots("Gov",[1,2]),[7],[8,9],[10])}
ITEMS[2014] = {
 "US Senate": named("CC410b",slots("Sen",[1,2,3]),[4],[5,6],[7]),
 "US House": named("CC412",slots("House",[1,2,3]),[7],[8,9],[10]),
 "Governor": named("CC411",slots("Gov",[1,2]),[7],[8,9],[10])}
ITEMS[2016] = {
 "US Senate": named("CC16_410b",slots("Sen",[1,2,3,8]),[4],[5,6],[7]),
 "US House": named("CC16_412",slots("House",[1,2,3,4,10,11,12,13,14,15,16]),[7],[8,9],[90]),
 "Governor": named("CC16_411",slots("Gov",[1,2,3]),[7],[8,9],[10])}
for y,p in ((2010,""),(2012,""),(2014,""),(2016,"CC16_")):
    b = "CC413" if not p else "CC16_413"
    for k,o in zip("abcd",("Attorney General","Secretary of State","State Senate","State House")):
        ITEMS[y][o] = generic(b+k)
ITEMS[2018] = {
 "US Senate": named("CC18_410b",slots("Sen",[1,2,3]),[4],[5],[7]),
 "US House": named("CC18_412",slots("House",[1,2,3,4,10,11,12]),[7],[8],[90]),
 "Governor": named("CC18_411",slots("Gov",[1,2,3]),[7],[8],[10]),
 "Attorney General": named("CC18_420a",slots("Att",[1,2],False),[3],[4],[5]),
 "Secretary of State": named("CC18_420b",slots("Sec",[1,2],False),[3],[4],[5]),
 "State Senate": generic("CC18_413c"), "State House": generic("CC18_413d")}
ITEMS[2020] = {
 "US Senate": named("CC20_411",slots("Sen",[1,2]),[4],[5,6],[7]),
 "US House": named("CC20_412",slots("House",[1,2,3,4,5,6,7,8,9]),[10],[11,12],[13]),
 "Governor": named("CC20_413",slots("Gov",[1,2]),[4],[5,6],[7]),
 "Attorney General": named("CC20_414a",slots("Att",[1,2,3],False),[4],[],[5]),
 "Secretary of State": named("CC20_414b",slots("Sec",[1,2,3],False),[4],[],[5]),
 "State Senate": generic("CC20_415c"), "State House": generic("CC20_415d")}
ITEMS[2022] = {
 "US Senate": named("CC22_411",slots("Sen",[1,2,3,4]),[5],[6,7],[8]),
 "US House": named("CC22_412",slots("House",[1,2,3,4,5,6,7,8]),[10],[11,12],[13]),
 "Governor": named("CC22_413",slots("Gov",[1,2,3]),[4],[5,6],[7]),
 "Attorney General": named("CC22_414a",slots("Att",[1,2,3],False),[4],[],[5]),
 "Secretary of State": named("CC22_414b",slots("Sec",[1,2,3],False),[4],[],[5]),
 "State Senate": generic("CC22_415c"), "State House": generic("CC22_415d")}
ITEMS[2024] = {
 "US Senate": named("CC24_411",slots("Sen",[1,2,3]),[5],[6],[8]),
 "US House": named("CC24_412",slots("House",[1,2,3,4,5]),[10],[11],[13]),
 "Governor": named("CC24_413",slots("Gov",[1,2,3]),[4],[5],[7]),
 "Attorney General": named("CC24_414a",slots("Att",[1,2,3],False),[4],[],[5]),
 "Secretary of State": named("CC24_414b",slots("Sec",[1,2,3],False),[4],[],[5]),
 "State Senate": generic("CC24_415c"), "State House": generic("CC24_415d")}
# 2018 straight-ticket fill-in, as in analysisHQ.Rmd
ST18 = {"US Senate","Governor","US House","Attorney General","Secretary of State"}
FIPS = {1:"ALABAMA",2:"ALASKA",4:"ARIZONA",5:"ARKANSAS",6:"CALIFORNIA",8:"COLORADO",9:"CONNECTICUT",10:"DELAWARE",11:"DISTRICT OF COLUMBIA",12:"FLORIDA",13:"GEORGIA",15:"HAWAII",16:"IDAHO",17:"ILLINOIS",18:"INDIANA",19:"IOWA",20:"KANSAS",21:"KENTUCKY",22:"LOUISIANA",23:"MAINE",24:"MARYLAND",25:"MASSACHUSETTS",26:"MICHIGAN",27:"MINNESOTA",28:"MISSISSIPPI",29:"MISSOURI",30:"MONTANA",31:"NEBRASKA",32:"NEVADA",33:"NEW HAMPSHIRE",34:"NEW JERSEY",35:"NEW MEXICO",36:"NEW YORK",37:"NORTH CAROLINA",38:"NORTH DAKOTA",39:"OHIO",40:"OKLAHOMA",41:"OREGON",42:"PENNSYLVANIA",44:"RHODE ISLAND",45:"SOUTH CAROLINA",46:"SOUTH DAKOTA",47:"TENNESSEE",48:"TEXAS",49:"UTAH",50:"VERMONT",51:"VIRGINIA",53:"WASHINGTON",54:"WEST VIRGINIA",55:"WISCONSIN",56:"WYOMING"}
ABB = dict(zip("AL AK AZ AR CA CO CT DE DC FL GA HI ID IL IN IA KS KY LA ME MD MA MI MN MS MO MT NE NV NH NJ NM NY NC ND OH OK OR PA RI SC SD TN TX UT VT VA WA WV WI WY".split(), FIPS.values()))
