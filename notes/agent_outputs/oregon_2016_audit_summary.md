I left your input unchanged. Below are **239 audit rows**: all 162 input rows plus 77 missing official entries.

`our_party` preserves `party_original`; `party_simplified` was consistent with it throughout. `party_result` flags both incorrect affiliations and omitted cross-nominations. The input’s broad “Independent/Not affiliated” category is accepted for either status, with the distinction noted. Missing records have blank input values and `mismatch` results. Districts are normalized to numbers.

```csv
office,office_district,candidate,our_party,official_parties,party_result,our_votes,official_votes,vote_result,note
State House,1,David Brock Smith,Republican Party,"Republican, Independent",mismatch,20274,20274,match,PDF p13; Cross-nominations omitted
State House,1,Tamie Kaufman,Libertarian Party,Libertarian,match,3507,3507,match,PDF p13
State House,1,Terry Brayer,Democratic Party,"Democrat, Working Families",mismatch,10129,10129,match,PDF p13; Cross-nominations omitted
State House,1,Write-in,,,mismatch,,45,mismatch,PDF p13; Missing write-in total (PDF Misc.)
State House,2,Dallas Heard,Republican Party,"Republican, Independent",mismatch,20024,20024,match,PDF p13; Cross-nominations omitted
State House,2,Write-in,,,mismatch,,512,mismatch,PDF p13; Missing write-in total (PDF Misc.)
State House,3,Carl Wilson,Republican Party,"Republican, Independent",mismatch,13273,22348,mismatch,PDF p13; Cross-nominations omitted; Input votes equal Steven Richie HD5
State House,3,Tom Johnson,Democratic Party,Democrat,match,22480,8423,mismatch,PDF p13; Input votes equal Pam Marsh HD5
State House,3,Write-in,,,mismatch,,99,mismatch,PDF p13; Missing write-in total (PDF Misc.)
State House,4,Duane A Stark,Republican Party,"Republican, Independent",mismatch,21975,21975,match,PDF p13; Cross-nominations omitted
State House,4,Write-in,,,mismatch,,380,mismatch,PDF p13; Missing write-in total (PDF Misc.)
State House,5,Pam Marsh,Democratic Party,"Democrat, Independent, Working Families",mismatch,22480,22480,match,PDF p13; Cross-nominations omitted
State House,5,Steven Richie,Republican Party,Republican,match,13273,13273,match,PDF p13
State House,5,Write-in,,,mismatch,,88,mismatch,PDF p13; Missing write-in total (PDF Misc.)
State House,6,Mike Moran,Democratic Party,Democrat,match,12213,12213,match,PDF p14
State House,6,Sal Esquivel,Republican Party,"Republican, Independent",mismatch,15952,15952,match,PDF p14; Cross-nominations omitted
State House,6,Write-in,,,mismatch,,75,mismatch,PDF p14; Missing write-in total (PDF Misc.)
State House,7,Cedric Hayden,Republican Party,Republican,match,19629,19629,match,PDF p14; Input name: Hayden Cedric
State House,7,Fergus Mclean,Independent/Not affiliated,"Independent, Pacific Green, Progressive",mismatch,3185,3185,match,PDF p14; Cross-nominations omitted; Input merges Independent and nonaffiliated
State House,7,Vincent T Portulano,Democratic Party,Democrat,match,7148,7148,match,PDF p14
State House,7,Write-in,,,mismatch,,76,mismatch,PDF p14; Missing write-in total (PDF Misc.)
State House,8,Martha Sherwood,Libertarian Party,Libertarian,match,1434,1434,match,PDF p14
State House,8,Mary M Tucker,Republican Party,Republican,match,9244,9244,match,PDF p14
State House,8,Paul R Holvey,Democratic Party,"Democrat, Working Families",mismatch,24300,24300,match,PDF p14; Cross-nominations omitted
State House,8,Write-in,,,mismatch,,80,mismatch,PDF p14; Missing write-in total (PDF Misc.)
State House,9,Caddy McKeown,Democratic Party,"Democrat, Independent",mismatch,15437,15437,match,PDF p14; Cross-nominations omitted; Input name: Caddy Mckeown
State House,9,Guy Rosinbaum,Libertarian Party,Libertarian,match,1197,1197,match,PDF p14
State House,9,Teri Grier,Republican Party,Republican,match,14326,14326,match,PDF p14
State House,9,Write-in,,,mismatch,,44,mismatch,PDF p14; Missing write-in total (PDF Misc.)
State House,10,David Gomberg,Democratic Party,"Democrat, Independent",mismatch,17499,17499,match,PDF p14; Cross-nominations omitted
State House,10,Thomas M Donohue,Republican Party,Republican,match,13524,13524,match,PDF p14; Input name: Thomas M Donoue
State House,10,Write-in,,,mismatch,,91,mismatch,PDF p14; Missing write-in total (PDF Misc.)
State House,11,Joe Potwora,Republican Party,"Republican, Independent",mismatch,15318,15318,match,PDF p15; Cross-nominations omitted
State House,11,Phil Barnhart,Democratic Party,"Democrat, Working Families",mismatch,17585,17585,match,PDF p15; Cross-nominations omitted
State House,11,Write-in,,,mismatch,,72,mismatch,PDF p15; Missing write-in total (PDF Misc.)
State House,12,John Lively,Democratic Party,"Democrat, Independent",mismatch,16237,16237,match,PDF p15; Cross-nominations omitted
State House,12,Robert Schwartz,Republican Party,Republican,match,9742,9742,match,PDF p15
State House,12,Write-in,,,mismatch,,96,mismatch,PDF p15; Missing write-in total (PDF Misc.)
State House,13,Christopher Tsekouras,Libertarian Party,Libertarian,match,1052,1052,match,PDF p15
State House,13,Laura D Cooper,Republican Party,Republican,match,9879,9879,match,PDF p15
State House,13,Nancy Nathanson,Democratic Party,"Democrat, Independent",mismatch,21648,21648,match,PDF p15; Cross-nominations omitted
State House,13,Write-in,,,mismatch,,71,mismatch,PDF p15; Missing write-in total (PDF Misc.)
State House,14,Julie Fahey,Democratic Party,"Democrat, Working Families",mismatch,16292,16292,match,PDF p15; Cross-nominations omitted
State House,14,Kathy Lamberg,Republican Party,"Republican, Independent",mismatch,15062,15062,match,PDF p15; Cross-nominations omitted
State House,14,Write-in,,,mismatch,,67,mismatch,PDF p15; Missing write-in total (PDF Misc.)
State House,15,Andy Olson,Republican Party,"Republican, Independent, Democrat",mismatch,25175,25175,match,PDF p15; Cross-nominations omitted
State House,15,Cynthia Hyatt,Progressive Party,Progressive,match,5051,5051,match,PDF p15
State House,15,Write-in,,,mismatch,,163,mismatch,PDF p15; Missing write-in total (PDF Misc.)
State House,16,Andrew Freborg,Libertarian Party,Libertarian,match,1484,1484,match,PDF p16
State House,16,Dan Rayfield,Democratic Party,"Democrat, Independent",mismatch,17921,17921,match,PDF p16; Cross-nominations omitted
State House,16,Judson McClure,Republican Party,Republican,match,6474,6474,match,PDF p16
State House,16,Sami Al-AbdRabbuh,Progressive Party,Progressive,match,4934,4934,match,PDF p16; Input name: Sami AlAbdRabbuh
State House,16,Write-in,,,mismatch,,58,mismatch,PDF p16; Missing write-in total (PDF Misc.)
State House,17,Jeffrey D Goodwin,Independent/Not affiliated,"Independent, Libertarian",mismatch,6113,6113,match,PDF p16; Cross-nominations omitted; Input merges Independent and nonaffiliated
State House,17,Sherrie Sprenger,Republican Party,"Republican, Democrat",mismatch,22673,22673,match,PDF p16; Cross-nominations omitted
State House,17,Write-in,,,mismatch,,182,mismatch,PDF p16; Missing write-in total (PDF Misc.)
State House,18,Patrick Marnell,Libertarian Party,Libertarian,match,836,836,match,PDF p16
State House,18,Tom Kane,Democratic Party,"Democrat, Working Families",mismatch,9565,9565,match,PDF p16; Cross-nominations omitted
State House,18,Victor S Gilliam,Republican Party,"Republican, Independent",mismatch,19250,19250,match,PDF p16; Cross-nominations omitted
State House,18,Write-in,,,mismatch,,82,mismatch,PDF p16; Missing write-in total (PDF Misc.)
State House,19,Jodi Hack,Republican Party,"Republican, Independent",mismatch,17805,17805,match,PDF p16; Cross-nominations omitted
State House,19,Larry Trott,Democratic Party,Democrat,match,11337,11337,match,PDF p16
State House,19,Write-in,,,mismatch,,110,mismatch,PDF p16; Missing write-in total (PDF Misc.)
State House,20,Laura S Morett,Republican Party,Republican,match,15409,15409,match,PDF p16
State House,20,Paul Evans,Democratic Party,"Democrat, Independent, Working Families",mismatch,17408,17408,match,PDF p16; Cross-nominations omitted
State House,20,Write-in,,,mismatch,,77,mismatch,PDF p16; Missing write-in total (PDF Misc.)
State House,21,Alvin M Klausen Jr,Independent/Not affiliated,Independent,match,1420,1420,match,PDF p17; Input merges Independent and nonaffiliated
State House,21,Brian Clem,Democratic Party,Democrat,match,12313,12313,match,PDF p17
State House,21,Doug Rodgers,Republican Party,Republican,match,8338,8338,match,PDF p17
State House,21,Write-in,,,mismatch,,106,mismatch,PDF p17; Missing write-in total (PDF Misc.)
State House,22,Patti Milne,Republican Party,"Republican, Independent",mismatch,7711,7711,match,PDF p17; Cross-nominations omitted
State House,22,Teresa Alonso Leon,Democratic Party,"Democrat, Working Families",mismatch,9604,9604,match,PDF p17; Cross-nominations omitted
State House,22,Write-in,,,mismatch,,61,mismatch,PDF p17; Missing write-in total (PDF Misc.)
State House,23,Alex Polikoff,Pacific Green Party,Pacific Green,match,1906,1906,match,PDF p17
State House,23,Garrett Leeds,Libertarian Party,Libertarian,match,1395,1395,match,PDF p17
State House,23,Jim Thompson,Independent/Not affiliated,Independent,match,12370,12370,match,PDF p17; Input merges Independent and nonaffiliated
State House,23,Mike Nearman,Republican Party,Republican,match,17563,17563,match,PDF p17
State House,23,Write-in,,,mismatch,,53,mismatch,PDF p17; Missing write-in total (PDF Misc.)
State House,24,Ken Moore,Democratic Party,"Democrat, Working Families",mismatch,13958,13958,match,PDF p17; Cross-nominations omitted
State House,24,Ron Noble,Republican Party,"Republican, Independent",mismatch,17070,17070,match,PDF p17; Cross-nominations omitted
State House,24,Write-in,,,mismatch,,62,mismatch,PDF p17; Missing write-in total (PDF Misc.)
State House,25,Bill Post,Republican Party,"Republican, Independent",mismatch,18552,18552,match,PDF p17; Cross-nominations omitted
State House,25,Sharon P Freeman,Democratic Party,Democrat,match,10528,10528,match,PDF p17
State House,25,Write-in,,,mismatch,,71,mismatch,PDF p17; Missing write-in total (PDF Misc.)
State House,26,A Richard Vial,Republican Party,Republican,match,18704,18704,match,PDF p18
State House,26,Ray M Lister,Democratic Party,"Democrat, Independent, Working Families",mismatch,15365,15365,match,PDF p18; Cross-nominations omitted
State House,26,Write-in,,,mismatch,,47,mismatch,PDF p18; Missing write-in total (PDF Misc.)
State House,27,Sheri Malstrom,Democratic Party,"Democrat, Independent, Republican",mismatch,22504,22504,match,PDF p18; Cross-nominations omitted
State House,27,Write-in,,,mismatch,,500,mismatch,PDF p18; Missing write-in total (PDF Misc.)
State House,28,Gary M Carlson,Republican Party,Republican,match,9481,9481,match,PDF p18
State House,28,Jeff Barker,Democratic Party,"Democrat, Independent, Working Families",mismatch,17107,17107,match,PDF p18; Cross-nominations omitted
State House,28,Write-in,,,mismatch,,112,mismatch,PDF p18; Missing write-in total (PDF Misc.)
State House,29,Juanita Lint,Republican Party,"Republican, Libertarian",mismatch,9833,9833,match,PDF p18; Cross-nominations omitted
State House,29,Susan McLain,Democratic Party,"Democrat, Working Families, Independent",mismatch,14248,14248,match,PDF p18; Cross-nominations omitted
State House,29,Write-in,,,mismatch,,90,mismatch,PDF p18; Missing write-in total (PDF Misc.)
State House,30,Dan Mason,Republican Party,"Republican, Independent",mismatch,15336,11473,mismatch,PDF p18; Cross-nominations omitted; Two-row vote lag in PDF candidate order
State House,30,Janeen Sollman,Democratic Party,"Democrat, Working Families",mismatch,15336,15336,match,PDF p18; Cross-nominations omitted
State House,30,Kyle Markley,Libertarian Party,Libertarian,match,2498,2498,match,PDF p18
State House,30,Write-in,,,mismatch,,61,mismatch,PDF p18; Missing write-in total (PDF Misc.)
State House,31,Brad Witt,Democratic Party,"Democrat, Independent, Republican",mismatch,2498,25003,mismatch,PDF p18; Cross-nominations omitted; Two-row vote lag in PDF candidate order
State House,31,Robert Miller,Libertarian Party,Libertarian,match,11473,5812,mismatch,PDF p18; Two-row vote lag in PDF candidate order
State House,31,Write-in,,,mismatch,,252,mismatch,PDF p18; Missing write-in total (PDF Misc.)
State House,32,Bruce L Bobek,Republican Party,Republican,match,25003,14157,mismatch,PDF p19; Two-row vote lag in PDF candidate order
State House,32,Deborah Boone,Democratic Party,"Democrat, Independent",mismatch,5812,18540,mismatch,PDF p19; Cross-nominations omitted; Two-row vote lag in PDF candidate order
State House,32,Write-in,,,mismatch,,97,mismatch,PDF p19; Missing write-in total (PDF Misc.)
State House,33,John Verbeek,Independent/Not affiliated,Republican,mismatch,18540,10686,mismatch,PDF p19; Wrong party label; Input merges Independent and nonaffiliated; Two-row vote lag in PDF candidate order
State House,33,Mitch Greenlick,Republican Party,"Democrat, Independent",mismatch,14157,24466,mismatch,PDF p19; Wrong party label; Two-row vote lag in PDF candidate order
State House,33,Write-in,,,mismatch,,77,mismatch,PDF p19; Missing write-in total (PDF Misc.)
State House,34,Donald E Hershiser,Democratic Party,"Independent, Republican",mismatch,9875,9875,match,PDF p19; Wrong party label
State House,34,Ken Helm,Democratic Party,"Democrat, Working Families",mismatch,18606,18606,match,PDF p19; Cross-nominations omitted
State House,34,Write-in,,,mismatch,,86,mismatch,PDF p19; Missing write-in total (PDF Misc.)
State House,35,Jessica L Cousineau,Democratic Party,"Independent, Republican",mismatch,11752,11752,match,PDF p19; Wrong party label; Input name: Jessica L Cossineau
State House,35,Margaret Doherty,Independent/Not affiliated,"Democrat, Working Families",mismatch,19609,19609,match,PDF p19; Wrong party label; Input merges Independent and nonaffiliated
State House,35,Write-in,,,mismatch,,106,mismatch,PDF p19; Missing write-in total (PDF Misc.)
State House,36,Amanda Burnham,Libertarian Party,Libertarian,match,3519,3519,match,PDF p19
State House,36,Jennifer Williamson,Libertarian Party,"Democrat, Independent, Working Families",mismatch,28875,28875,match,PDF p19; Wrong party label; Input name: Jennifer WIlliamson
State House,36,Write-in,,,mismatch,,149,mismatch,PDF p19; Missing write-in total (PDF Misc.)
State House,37,Julie Parrish,Republican Party,"Republican, Independent",mismatch,18971,18971,match,PDF p20; Cross-nominations omitted
State House,37,Paul Southwick,Republican Party,"Democrat, Working Families",mismatch,15393,15393,match,PDF p20; Wrong party label
State House,37,Ryan R Haffner,Democratic Party,Libertarian,mismatch,830,830,match,PDF p20; Wrong party label
State House,37,Write-in,,,mismatch,,63,mismatch,PDF p20; Missing write-in total (PDF Misc.)
State House,38,Ann Lininger,Democratic Party,"Democrat, Independent, Working Families",mismatch,26675,26675,match,PDF p20; Cross-nominations omitted
State House,38,Patrick De Klotz,Democratic Party,Republican,mismatch,11533,11533,match,PDF p20; Wrong party label
State House,38,Write-in,,,mismatch,,68,mismatch,PDF p20; Missing write-in total (PDF Misc.)
State House,39,Bill Kennemer,,"Republican, Independent",mismatch,,22160,mismatch,PDF p20; Missing candidate
State House,39,Charles Gallia,Republican Party,Democrat,mismatch,10963,10963,match,PDF p20; Wrong party label
State House,39,Kenny Sernach,Libertarian Party,Libertarian,match,1009,1009,match,PDF p20
State House,39,Write-in,,,mismatch,,53,mismatch,PDF p20; Missing write-in total (PDF Misc.)
State House,40,Christine VanOrder,Independent/Not affiliated,Nonaffiliated,match,865,865,match,PDF p20; Input merges Independent and nonaffiliated
State House,40,Evon Tekorius,Republican Party,Republican,match,13829,13829,match,PDF p20
State House,40,Jeffrey J Langan,Libertarian Party,"Libertarian, Independent",mismatch,850,850,match,PDF p20; Cross-nominations omitted
State House,40,Mark Meek,Democratic Party,"Democrat, Independent",mismatch,16282,16282,match,PDF p20; Cross-nominations omitted
State House,40,Write-in,,,mismatch,,83,mismatch,PDF p20; Missing write-in total (PDF Misc.)
State House,41,Karin Power,Democratic Party,"Democrat, Independent, Working Families",mismatch,24589,24589,match,PDF p20; Cross-nominations omitted
State House,41,Tim McMenamin,Republican Party,Republican,match,9199,9799,mismatch,PDF p20
State House,41,Write-in,,,mismatch,,76,mismatch,PDF p20; Missing write-in total (PDF Misc.)
State House,42,James E Stubbs,Independent/Not affiliated,Independent,match,2459,2459,match,PDF p21; Input merges Independent and nonaffiliated
State House,42,Jeremy Wilson,Libertarian Party,Libertarian,match,1739,1739,match,PDF p21
State House,42,Rob Nosse,Democratic Party,"Democrat, Working Families",mismatch,33894,33894,match,PDF p21; Cross-nominations omitted
State House,42,Write-in,,,mismatch,,115,mismatch,PDF p21; Missing write-in total (PDF Misc.)
State House,43,Tawna Sanchez,Democratic Party,"Democrat, Independent",mismatch,31052,31052,match,PDF p21; Cross-nominations omitted
State House,43,Write-in,,,mismatch,,457,mismatch,PDF p21; Missing write-in total (PDF Misc.)
State House,44,Joe Rowe,Pacific Green Party,"Pacific Green, Progressive",mismatch,5700,5700,match,PDF p21; Cross-nominations omitted
State House,44,Tina Kotek,Democratic Party,"Democrat, Working Families, Independent",mismatch,23288,23288,match,PDF p21; Cross-nominations omitted
State House,44,Write-in,,,mismatch,,241,mismatch,PDF p21; Missing write-in total (PDF Misc.)
State House,45,Barbara Smith Warner,Democratic Party,"Democrat, Independent, Working Families",mismatch,24843,24843,match,PDF p21; Cross-nominations omitted; Input name: Barbara Warner Smith
State House,45,Write-in,,,mismatch,,488,mismatch,PDF p21; Missing write-in total (PDF Misc.)
State House,46,Alissa Keny-Guyer,Democratic Party,"Democrat, Working Families, Independent",mismatch,23366,23366,match,PDF p21; Cross-nominations omitted; Input name: Alissa KenyGuyer
State House,46,Write-in,,,mismatch,,488,mismatch,PDF p21; Missing write-in total (PDF Misc.)
State House,47,Diego Hernandez,Democratic Party,"Democrat, Working Families",mismatch,14323,14323,match,PDF p21; Cross-nominations omitted
State House,47,Michael P Langley,Independent/Not affiliated,"Independent, Republican",mismatch,7025,7025,match,PDF p21; Cross-nominations omitted; Input merges Independent and nonaffiliated
State House,47,Write-in,,,mismatch,,58,mismatch,PDF p21; Missing write-in total (PDF Misc.)
State House,48,Gary Dye,Libertarian Party,Libertarian,match,1130,1130,match,PDF p22
State House,48,George (Sonny) Yellott,Republican Party,Republican,match,6774,6774,match,PDF p22; Input name: Geo W Yellott
State House,48,Jeff Reardon,Democratic Party,"Democrat, Independent",mismatch,15154,15154,match,PDF p22; Cross-nominations omitted
State House,48,Timothy Crawley,Independent/Not affiliated,Nonaffiliated,match,956,956,match,PDF p22; Input merges Independent and nonaffiliated
State House,48,Write-in,,,mismatch,,69,mismatch,PDF p22; Missing write-in total (PDF Misc.)
State House,49,Chris Gorsek,Democratic Party,"Democrat, Republican, Independent",mismatch,16076,16076,match,PDF p22; Cross-nominations omitted
State House,49,Write-in,,,mismatch,,582,mismatch,PDF p22; Missing write-in total (PDF Misc.)
State House,50,Carla Piluso,Democratic Party,"Democrat, Working Families",mismatch,11840,11840,match,PDF p22; Cross-nominations omitted
State House,50,Michael Calcagno,Independent/Not affiliated,Independent,match,4433,4433,match,PDF p22; Input merges Independent and nonaffiliated
State House,50,Stella Armstrong,Republican Party,Republican,match,7254,7254,match,PDF p22
State House,50,Write-in,,,mismatch,,33,mismatch,PDF p22; Missing write-in total (PDF Misc.)
State House,51,Janelle S Bynum,Democratic Party,"Democrat, Working Families",mismatch,14310,14310,match,PDF p22; Cross-nominations omitted
State House,51,Lori Chavez-DeRemer,Republican Party,"Republican, Independent",mismatch,13746,13746,match,PDF p22; Cross-nominations omitted; Input name: Lori ChavezDeRemer
State House,51,Write-in,,,mismatch,,86,mismatch,PDF p22; Missing write-in total (PDF Misc.)
State House,52,Mark Johnson,Republican Party,"Republican, Independent",mismatch,17582,17582,match,PDF p22; Cross-nominations omitted
State House,52,Mark Reynolds,Democratic Party,"Democrat, Working Families",mismatch,14047,14047,match,PDF p22; Cross-nominations omitted
State House,52,Write-in,,,mismatch,,59,mismatch,PDF p22; Missing write-in total (PDF Misc.)
State House,53,Gene Whisnant,Republican Party,"Republican, Independent",mismatch,24425,24425,match,PDF p23; Cross-nominations omitted
State House,53,Michael Graham,Democratic Party,Democrat,match,11727,11727,match,PDF p23
State House,53,Write-in,,,mismatch,,60,mismatch,PDF p23; Missing write-in total (PDF Misc.)
State House,54,Gena Goodman-Campbell,Democratic Party,"Democrat, Working Families",mismatch,17804,17804,match,PDF p23; Cross-nominations omitted; Input name: Gena CampbellGoodman
State House,54,Knute Buehler,Republican Party,"Republican, Independent",mismatch,19352,19352,match,PDF p23; Cross-nominations omitted
State House,54,Write-in,,,mismatch,,117,mismatch,PDF p23; Missing write-in total (PDF Misc.)
State House,55,Brie S Malarkey,Democratic Party,Democrat,match,7951,7951,match,PDF p23
State House,55,Mike McLane,Republican Party,"Republican, Independent",mismatch,24938,24938,match,PDF p23; Cross-nominations omitted
State House,55,Write-in,,,mismatch,,76,mismatch,PDF p23; Missing write-in total (PDF Misc.)
State House,56,Al Switzer,Democratic Party,"Democrat, Independent",mismatch,10983,10983,match,PDF p23; Cross-nominations omitted
State House,56,E Werner Reschke,Republican Party,Republican,match,13272,13272,match,PDF p23
State House,56,Jonah Hakanson,Independent/Not affiliated,Nonaffiliated,match,2961,2961,match,PDF p23; Input merges Independent and nonaffiliated
State House,56,Write-in,,,mismatch,,66,mismatch,PDF p23; Missing write-in total (PDF Misc.)
State House,57,Greg Smith,Republican Party,"Republican, Independent, Democrat",mismatch,17432,17432,match,PDF p23; Cross-nominations omitted
State House,57,Write-in,,,mismatch,,222,mismatch,PDF p23; Missing write-in total (PDF Misc.)
State House,58,Greg Barreto,Republican Party,"Republican, Democrat, Independent",mismatch,23010,23010,match,PDF p24; Cross-nominations omitted
State House,58,Write-in,,,mismatch,,642,mismatch,PDF p24; Missing write-in total (PDF Misc.)
State House,59,John E Huffman,Republican Party,"Republican, Independent",mismatch,21392,21392,match,PDF p24; Cross-nominations omitted
State House,59,Tyler J Gabriel,Democratic Party,Democrat,match,8982,8982,match,PDF p24
State House,59,Write-in,,,mismatch,,81,mismatch,PDF p24; Missing write-in total (PDF Misc.)
State House,60,Cliff Bentz,Republican Party,"Republican, Democrat, Independent",mismatch,22339,22339,match,PDF p24; Cross-nominations omitted
State House,60,Write-in,,,mismatch,,352,mismatch,PDF p24; Missing write-in total (PDF Misc.)
State Senate,1,Jeff Kruse,Republican Party,"Republican, Independent",mismatch,45775,45775,match,PDF p9; Cross-nominations omitted
State Senate,1,Timm Rolek,Democratic Party,Democrat,match,16476,16476,match,PDF p9
State Senate,1,Write-in,,,mismatch,,106,mismatch,PDF p9; Missing write-in total (PDF Misc.)
State Senate,2,Herman Baertschiger Jr,Republican Party,"Republican, Democrat, Independent",mismatch,43535,43535,match,PDF p9; Cross-nominations omitted
State Senate,2,Write-in,,,mismatch,,1075,mismatch,PDF p9; Missing write-in total (PDF Misc.)
State Senate,3,Alan DeBoer,Republican Party,Republican,match,32980,32980,match,PDF p9
State Senate,3,Tonia Moro,Democratic Party,Democrat,match,32585,32585,match,PDF p9
State Senate,3,Write-in,,,mismatch,,147,mismatch,PDF p9; Missing write-in total (PDF Misc.)
State Senate,5,Arnie Roblan,Democratic Party,"Democrat, Working Families",mismatch,30388,30388,match,PDF p9; Cross-nominations omitted
State Senate,5,Dan Souza,Libertarian Party,Libertarian,match,2568,2568,match,PDF p9
State Senate,5,Dick Anderson,Republican Party,"Republican, Independent",mismatch,30039,30039,match,PDF p9; Cross-nominations omitted
State Senate,5,Write-in,,,mismatch,,99,mismatch,PDF p9; Missing write-in total (PDF Misc.)
State Senate,9,Fred Frank Girod,Republican Party,"Republican, Independent",mismatch,40655,40655,match,PDF p10; Cross-nominations omitted
State Senate,9,Jack Stillwell,Libertarian Party,Libertarian,match,2503,2503,match,PDF p10
State Senate,9,Rich Harisay,Democratic Party,Democrat,match,15901,15901,match,PDF p10
State Senate,9,Write-in,,,mismatch,,120,mismatch,PDF p10; Missing write-in total (PDF Misc.)
State Senate,12,Brian J Boquist,Republican Party,"Republican, Independent",mismatch,39908,39908,match,PDF p10; Cross-nominations omitted
State Senate,12,Ross Swartzendruber,Democratic Party,Democrat,match,23441,23441,match,PDF p10
State Senate,12,Write-in,,,mismatch,,137,mismatch,PDF p10; Missing write-in total (PDF Misc.)
State Senate,14,Mark Hass,Democratic Party,"Democrat, Independent, Republican",mismatch,44338,44338,match,PDF p10; Cross-nominations omitted
State Senate,14,Write-in,,,mismatch,,1271,mismatch,PDF p10; Missing write-in total (PDF Misc.)
State Senate,18,Ginny Burdick,Democratic Party,"Democrat, Independent, Republican",mismatch,51491,51491,match,PDF p10; Cross-nominations omitted
State Senate,18,Write-in,,,mismatch,,1349,mismatch,PDF p10; Missing write-in total (PDF Misc.)
State Senate,21,James Ofsink,Progressive Party,"Progressive, Pacific Green",mismatch,10390,10390,match,PDF p11; Cross-nominations omitted
State Senate,21,Josh Howard,Libertarian Party,Libertarian,match,5852,5852,match,PDF p11
State Senate,21,Kathleen Taylor,Democratic Party,"Democrat, Working Families, Independent",mismatch,54520,54520,match,PDF p11; Cross-nominations omitted
State Senate,21,Write-in,,,mismatch,,322,mismatch,PDF p11; Missing write-in total (PDF Misc.)
State Senate,22,Eugene A Newell Jr,Libertarian Party,Libertarian,match,5321,5321,match,PDF p11
State Senate,22,Lew Frederick,Democratic Party,"Democrat, Working Families, Independent",mismatch,60803,60803,match,PDF p11; Cross-nominations omitted
State Senate,22,Write-in,,,mismatch,,290,mismatch,PDF p11; Missing write-in total (PDF Misc.)
State Senate,23,Michael Dembrow,Democratic Party,"Democrat, Working Families",mismatch,48722,48722,match,PDF p11; Cross-nominations omitted
State Senate,23,Write-in,,,mismatch,,1071,mismatch,PDF p11; Missing write-in total (PDF Misc.)
State Senate,25,Jeffrey Ricks,Libertarian Party,Libertarian,match,1854,1854,match,PDF p11; Input district typo: Dsitrict 25
State Senate,25,Laurie Monnes Anderson,Democratic Party,"Democrat, Independent, Working Families",mismatch,25339,25339,match,PDF p11; Cross-nominations omitted; Input name: Laurie Anderson Monnes
State Senate,25,Tamie Tlustos-Arnold,Republican Party,Republican,match,18472,18742,mismatch,PDF p11; Input name: Tamie TlustosArnold
State Senate,25,Write-in,,,mismatch,,75,mismatch,PDF p11; Missing write-in total (PDF Misc.)
State Senate,27,Greg Delgado,Democratic Party,"Democrat, Working Families",mismatch,28933,28933,match,PDF p11; Cross-nominations omitted
State Senate,27,Tim Knopp,Republican Party,"Republican, Independent",mismatch,44691,44691,match,PDF p11; Cross-nominations omitted
State Senate,27,Write-in,,,mismatch,,147,mismatch,PDF p11; Missing write-in total (PDF Misc.)
State Senate,28,Dennis Linthicum,Republican Party,"Republican, Independent",mismatch,37119,37119,match,PDF p11; Cross-nominations omitted
State Senate,28,Todd Kepple,Democratic Party,Democrat,match,23153,23153,match,PDF p11; Input name: Tod Knepple; Certified PDF 23153 overrides online 22933
State Senate,28,Write-in,,,mismatch,,283,mismatch,PDF p11; Missing write-in total (PDF Misc.)
State Senate,29,Barbara E Dickerson,Independent/Not affiliated,Independent,match,9114,9114,match,PDF p12; Input merges Independent and nonaffiliated
State Senate,29,Bill Hansell,Republican Party,"Republican, Democrat",mismatch,37785,37785,match,PDF p12; Cross-nominations omitted
State Senate,29,Write-in,,,mismatch,,176,mismatch,PDF p12; Missing write-in total (PDF Misc.)
State Senate,30,Ted Ferrioli,Republican Party,"Republican, Independent",mismatch,40237,40237,match,PDF p12; Cross-nominations omitted
State Senate,30,W Mark Stringer,Democratic Party,Democrat,match,17001,17001,match,PDF p12; Input name: Mark W Stringer
State Senate,30,Write-in,,,mismatch,,141,mismatch,PDF p12; Missing write-in total (PDF Misc.)
```

### Summary

- **Party labels:** 10 incorrect affiliations, all House. Another **87 rows omit cross-nominations**: 69 House, 18 Senate. Thus **97 existing rows have `party_result=mismatch`** under the full-nomination comparison.
- **Votes:** **11 incorrect counts**: 10 House, 1 Senate.
- **Missing:** Bill Kennemer, HD39, **22,160 votes**, plus all **76 district write-in totals**.
- **Extraneous input candidates:** None after reconciling the documented name errors.

**Pattern:** Not a file-wide one-row shift. Seven consecutive named-candidate entries in the PDF’s order, from Dan Mason through John Verbeek, carry the vote count from **two candidates earlier**, excluding write-ins. HD3’s two input counts equal HD5’s candidate counts. McMenamin and Tlustos-Arnold have separate numeric errors. Party errors cluster in HD33–39, interspersed with correct labels.

### Official totals under your D-first rule

Includes write-ins in **Other**; excludes undervotes and overvotes.

- **House:** **1,762,288** total. D **995,855 (56.5092%)**; R **676,755 (38.4021%)**; Other **89,678 (5.0887%)**.
- **Senate:** **928,968** total. D **554,411 (59.6803%)**; R **330,146 (35.5390%)**; Other **44,411 (4.7807%)**.

Write-ins contribute 9,033 House votes and 6,809 Senate votes. Your rule assigns Republican-first cross-nominees Olson, Sprenger, Greg Smith, Barreto, Bentz, Baertschiger and Hansell to **D**, because each also had a Democratic nomination.

### Sources and access issues

Votes come from the [certified PDF](https://records.sos.state.or.us/ORSOSCMSearch/Search/DocumentStream.ashx?uri=6873777), pp. 9–24. I checked every district’s county sums. Full nominations come from the SOS [House](https://results.oregonvotes.gov/resultsSW.aspx?type=HOUSE&map=CTY&eid=82) and [Senate](https://results.oregonvotes.gov/resultsSW.aspx?type=SENATE&map=CTY&eid=82) displays, which are labeled “Unofficial.”

**Source discrepancy:** SD28’s online display gives Todd Kepple 22,933; the certified PDF gives **23,153**, supported by its county figures. I used the PDF.

**Failed text-extraction attempts, subsequently recovered through browser access:**
- https://records.sos.state.or.us/ORSOSWebDrawer/Recordhtml/6873777
- https://results.oregonvotes.gov/resultsSW.aspx?type=HOUSE&map=CTY&eid=82
- https://results.oregonvotes.gov/resultsSW.aspx?type=SENATE&map=CTY&eid=82

No source URL remained inaccessible.