"""Arizona 2024 State Senate / State House, transcribed visually from the scanned signed
official canvass (STATE OF ARIZONA OFFICIAL CANVASS, report 11/22/2024 7:04:17 PM):
State Senator Districts 1-11 p.7, 12-22 p.8, 23-30 p.9; State Representative Districts 1-2 p.9,
3-8 p.10, 9-14 p.11, 15-22 p.12, 23-29 p.13, 30 p.14.
Each row: (party as printed, name as printed without the winner asterisk, [county values], TOTAL).
County values are the non-dash county cells, left to right; the script checks sum(county) == TOTAL.
No unexpired-term contests appear; write-ins are itemized only for qualified write-in candidates.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *

S, H = "State Senate", "State House"
DATA = {
 (S,1): [("REP","Mark Finchem",[737,94210],94947),("DEM","Mike S. Fogel",[944,48164],49108)],
 (S,2): [("REP","Shawnna Bolick",[52100],52100),("DEM","Judy Schwiebert",[48333],48333),("GRN","Dennis Pugsley",[2076],2076)],
 (S,3): [("REP","John Kavanagh",[110048],110048)],
 (S,4): [("REP","Carine Werner",[76079],76079),("DEM","Christine Marsh",[70614],70614)],
 (S,5): [("REP","Joshua Ortega",[31296],31296),("DEM","Lela Alston",[67425],67425)],
 (S,6): [("DEM","Theresa Hatathlie",[22600,30178,1470,1002,236,17235,0],72721)],
 (S,7): [("REP","Wendy Rogers",[10721,17654,22783,29592],80750),("DEM","Haley Creighton",[13909,7070,6287,16140],43406)],
 (S,8): [("REP","Roxana Holzapfel",[34528],34528),("DEM","Lauren Kuby",[53111],53111)],
 (S,9): [("REP","Robert Scantlebury",[39261],39261),("DEM","Eva Burch",[42072],42072)],
 (S,10): [("REP","David Christian Farnsworth",[67404,3157],70561),("DEM","Robert Doyle",[42527,1643],44170)],
 (S,11): [("REP","Joshua Ayala",[20095],20095),("DEM","Catherine Miranda",[52106],52106)],
 (S,12): [("REP","Cara Vicini",[50796],50796),("DEM",'Denise "Mitzi" Epstein',[70499],70499)],
 (S,13): [("REP","J.D. Mesnard",[62670],62670),("DEM","Sharon Lee Winters",[55287],55287)],
 (S,14): [("REP","Warren Petersen",[76251],76251),("DEM","Elizabeth Brown",[50554],50554)],
 (S,15): [("REP","Jake Hoffman",[51720,35860],87580),("DEM","Alan Smith",[26412,17357],43769),("IND","Evan Olson",[3576,2485],6061)],
 (S,16): [("REP",'Thomas "T.J." Shope Jr.',[110,9390,48886],58386),("DEM","Stacey Seaman",[464,10259,35165],45888)],
 (S,17): [("REP",'Venden "Vince" Leach',[71237,6477],77714),("DEM","John McLean",[69377,5292],74669)],
 (S,18): [("DEM","Priya Sundareshan",[89003],89003)],
 (S,19): [("REP","David Gowan",[33502,10691,2220,23658,1121],71192),("DEM","Bob Karp",[18486,2844,964,19362,899],42555)],
 (S,20): [("DEM","Sally Ann Gonzales",[65214],65214)],
 (S,21): [("DEM","Rosanna Gabaldón",[3441,47655,13186],64282)],
 (S,22): [("REP","Steve Robinson",[24812],24812),("DEM","Eva Diaz",[45253],45253)],
 (S,23): [("REP","Michelle Altherr",[17872,5681,11,13038],36602),("DEM","Brian Fernandez",[15624,10201,123,16710],42658)],
 (S,24): [("DEM","Analise Ortiz",[38436],38436)],
 (S,25): [("REP",'Timothy "Tim" Dunn',[59826,28705],88531)],
 (S,26): [("REP",'Victor "Vic" Harris',[15826],15826),("DEM","Flavio Bravo",[31198],31198)],
 (S,27): [("REP","Kevin Payne",[67274],67274)],
 (S,28): [("REP","Frank Carroll",[97174],97174),("DEM","Shauna Wood Dempsey (Write-In)",[1112],1112)],
 (S,29): [("REP","Janae Shamp",[70924],70924),("DEM","Eric Stafford",[48608],48608)],
 (S,30): [("REP","Hildy Angius",[5279,3632,82125,1177],92213),("DEM","J'aime MorgAine",[1934,1015,21991,355],25295)],
 (H,1): [("REP","Selina Bliss",[709,87982],88691),("REP","Quang Nguyen",[683,87043],87726),("DEM","Jay Ruby",[889,40022],40911),("DEM","Marcia Smith",[914,43285],44199)],
 (H,2): [("REP","Ari Daniel Bradshaw",[46810],46810),("REP","Justin Wilmeth",[46942],46942),("DEM","Stephanie Simacek",[47801],47801),("IND","Tom Simes",[15946],15946)],
 (H,3): [("REP","Joseph Chaplik",[93596],93596),("REP","Alexander Kolodin",[88693],88693),("DEM","Richard Corles",[55372],55372)],
 (H,4): [("REP","Pamela Carter",[69077],69077),("REP","Matt Gress",[75669],75669),("DEM","Kelli Butler",[66407],66407),("DEM","Karen Gresham",[64038],64038)],
 (H,5): [("REP",'Reina "Reina" Patocs',[31601],31601),("DEM","Sarah Liguori",[61889],61889),("DEM","Aaron Márquez",[59087],59087),("REP","Arthur Gonzales Sr. (Write-In)",[88],88)],
 (H,6): [("REP","Lloyd Johnson",[8694,12593,215,114,81,3988,0],25685),("REP","Rich King",[9173,12636,183,93,72,3586,0],25743),
         ("DEM","Mae Peshlakai",[15007,24596,1122,686,164,12666,0],54241),("DEM","Myron Tsosie",[17473,23911,1245,817,200,12686,0],56332)],
 (H,7): [("REP",'Walter "Walt" Blackman',[10093,16424,21140,26471],74128),("REP","David Marshall Sr.",[9429,15954,20893,26886],73162),
         ("DEM","Kevin Chiquete",[12581,6131,5012,14062],37786),("DEM","Nancy Hartl",[13206,6687,5780,15353],41026)],
 (H,8): [("REP","Caden Darrow",[35180],35180),("DEM","Janeen Connolly",[49065],49065),("DEM","Brian Garcia",[47977],47977),("GRN","Tre Rook",[7559],7559)],
 (H,9): [("REP","Kylie Barber",[35895],35895),("REP","Mary Ann Mendoza",[35553],35553),("DEM","Lorena Austin",[39041],39041),("DEM","Seth Blattman",[36823],36823)],
 (H,10): [("REP","Ralph Heap",[61049,2646],63695),("REP","Justin Olson",[62593,2861],65454),("DEM","Helen Hunter",[39426,1532],40958),("DEM","Stephanie Simmons",[39416,1510],40926)],
 (H,11): [("REP","Cesar Ivan Aleman",[17786],17786),("REP","Joseph Charles Charles Dailey",[17654],17654),("DEM","Junelle Cavero",[44318],44318),("DEM","Oscar De Los Santos",[47727],47727)],
 (H,12): [("REP","Lawrence Hudson",[49932],49932),("DEM",'Patricia "Patty" Contreras',[65931],65931),("DEM",'Anastasia "Stacey" Travers',[65115],65115),
          ("LBT","Marc Johnston (Write-In)",[89],89),("IND","Benjamin Wirtz (Write-In)",[35],35)],
 (H,13): [("REP","Jeff Weninger",[57486],57486),("REP","Julie Willoughby",[56914],56914),("DEM","Nicholas Gonzales",[51133],51133),("DEM","Brandy Reese",[52677],52677),("GRN","Cody Hannah",[3361],3361)],
 (H,14): [("REP","Laurin Hendrix",[75359],75359),("REP","Khyl Powell",[69985],69985),("GRN","Scott Menor",[28653],28653)],
 (H,15): [("REP","Neal Carter",[45106,30313],75419),("REP","Michael Way",[47312,31673],78985),("DEM","Barbara Beneitone",[27935,18433],46368)],
 (H,16): [("REP","Chris Lopez",[99,8192,40808],49099),("REP","Teresa Martinez",[156,8195,45432],53783),("DEM","Keith Seaman",[447,10222,34775],45444)],
 (H,17): [("REP","Rachel Jones",[65414,6206],71620),("REP","Cory McGarr",[62940,5964],68904),("DEM","Kevin Volk",[68742,5243],73985)],
 (H,18): [("REP",'Leonard "Len" Rosenblum',[48845],48845),("DEM","Nancy Gutierrez",[73290],73290),("DEM","Chris Mathis",[68197],68197)],
 (H,19): [("REP","Lupe Diaz",[29143,8376,1888,18845,936],59188),("REP","Gail Griffin",[31444,9591,2059,21366,1044],65504),("DEM","Gregg Frostrom Jr.",[18506,2689,973,19390,910],42468)],
 (H,20): [("DEM","Alma Hernandez",[53288],53288),("DEM","Betty Villegas",[49530],49530)],
 (H,21): [("REP","Christopher Kibbey",[2055,26112,5716],33883),("DEM","Consuelo Hernandez",[2698,35194,10391],48283),("DEM","Stephanie Stahl Hamilton",[2625,32681,7722],43028)],
 (H,22): [("REP",'Blaine "Bj" Griffin Sr.',[21499],21499),("REP","Diana Jones",[22086],22086),("DEM","Lupe Chavira Contreras",[41626],41626),("DEM","Elda Luna-Nájera",[36664],36664)],
 (H,23): [("REP","Michele Pena",[18373,5907,10,13677],37967),("DEM","Matias Rosales",[13264,7847,95,14582],35788),("DEM","Mariana Sandoval",[14584,8822,104,13865],37375)],
 (H,24): [("DEM","Anna Abeytia",[27183],27183),("DEM","Lydia Hernandez",[31744],31744)],
 (H,25): [("REP","Michael Carbone",[46623,21804],68427),("REP",'Nickolas "Nick" Kupper',[43277,20693],63970),("DEM",'William "Bill" Peter Olear',[30836,10741],41577)],
 (H,26): [("REP","Skyla Edwards",[13446],13446),("REP","Frank Roberts",[14359],14359),("DEM","Cesar Aguilar",[30035],30035),("DEM","Quantá Crews",[25976],25976)],
 (H,27): [("REP","Lisa Fink",[51499],51499),("REP","Tony Rivero",[50976],50976),("DEM","Deborah Howard",[45601],45601)],
 (H,28): [("REP","David Livingston",[79333],79333),("REP","Beverly Pingerelli",[79618],79618),("DEM","Barbara Jean Fike",[51780],51780)],
 (H,29): [("REP","Steve Montenegro",[66301],66301),("REP","James Taylor",[65431],65431),("DEM","Tanairí Ochoa-Martínez",[44776],44776),("DEM","Tom Tzitzura",[42535],42535)],
 (H,30): [("REP","Leo Biasiucci",[4273,3093,68671,1080],77117),("REP","John Gillette",[4521,3209,67587,1031],76348),("DEM","Monica Timberlake",[2125,1063,23134,376],26698)],
}
PM = {"REP": "Republican", "DEM": "Democrat", "GRN": "Green", "IND": "Independent/Nonpartisan", "LBT": "Libertarian"}
URL = "https://apps.azsos.gov/election/2024/ge/canvass/20241105_GeneralCanvass_Signed.pdf"
b = Builder("AZ", URL)
nfail = nmulti = 0
for (office, dist), cands in DATA.items():
    b.contest(office, dist)
    for party, name, cvals, total in cands:
        if len(cvals) > 1: nmulti += 1
        if sum(cvals) != total:
            nfail += 1; print("COUNTY-SUM FAIL", office, dist, name, cvals, total)
        wi = name.endswith("(Write-In)")
        nm = name.replace("(Write-In)", "").strip()
        b.add(office, dist, nm, party + (" (Write-In)" if wi else ""), PM[party], total,
              note="qualified write-in candidate; coded by the party printed in the canvass" if wi else None)
print(f"county-sum checks: {sum(len(c) for c in DATA.values())} candidates, {nmulti} multi-county, failures {nfail}")
assert sorted(d for (o, d) in DATA if o == S) == list(range(1, 31)) and sorted(d for (o, d) in DATA if o == H) == list(range(1, 31))
rows, bad = b.write()
import collections
for off in (S, H):
    v = collections.Counter(); 
    for r in rows:
        if r["office"] == off:
            k = r["party_simplified"] if r["party_simplified"] in ("Democrat", "Republican") else "Other"
            v[k] += r["votes"]
    t = sum(v.values())
    print(off, {k: f"{100*x/t:.2f}%" for k, x in v.items()}, "total", int(t))
