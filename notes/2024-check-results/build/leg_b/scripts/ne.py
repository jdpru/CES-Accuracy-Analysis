import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
URL = "https://sos.nebraska.gov/sites/default/files/doc/elections/2024/2024%20General%20Canvass%20Book.pdf"
# Official Report pp.20-22 "Member of the Legislature" district Total rows (transcribed from the text layer; county rows sum-checked by eye in the report)
D = {1: [("Dennis Schaardt", 8302), ("Robert Hallstrom", 8905)], 3: [("Felix Ungerman", 7325), ("Victor Rountree", 7494)],
     5: [("Margo R. Juarez", 6275), ("Gilbert Ayala", 4610)], 7: [("Dunixi Guereca", 4497), ("Tim C. Pendrell", 3296)],
     9: [("Julia K. Palzer", 4287), ("John Cavanaugh Jr.", 10070)], 11: [("Terrell McKinney", 9025), ("Write-In Scattering", 373)],
     13: [("Nick Batter", 7156), ("Ashlei Spivey", 7307)], 15: [("Dave Wordekemper", 9164), ("Roxie Kracl", 8218)],
     17: [("Glen Meyer", 6042), ("Mike Albrecht", 5510)], 19: [("Rob Dover", 8992), ("Jeanne M. Reigle", 7485)],
     21: [("Seth Derner", 7689), ("Beau Ballard", 9509)], 23: [("Dennis C. Fujan", 7873), ("Jared Storm", 9569)],
     25: [("Carolyn Bosn", 12707), ("Nicki Behmer Popp", 11264)], 27: [("Jason Prokop", 7201), ("Dawn Liphardt", 6502)],
     29: [("Eliot Bostar", 14084)], 31: [("Kathleen Kauth", 10664), ("Mary Ann Folchert", 9064)],
     33: [("Michelle R. Smith", 5767), ("Dan Lonowski", 11875)], 35: [("Dan Quick", 4997), ("Ray Aguilar", 4862)],
     37: [("Stanley Clouse", 9776), ("Lana Peister", 6859)], 39: [("Tony Sorrentino", 11847), ("Allison Heimes", 10896)],
     41: [("Daniel D. McKeon", 9311), ("Ethan Clark", 8581)], 43: [("Tanya Storer", 11519), ("Tony Tangwall", 7453)],
     45: [("Rita Sanders", 8062), ("Sarah F. Centineo", 7187)], 47: [("Paul E. Strommen", 12253), ("Larry L.S. Bolinger", 3630)],
     49: [("Bob Andersen", 11155), ("Jen Day", 10247)]}
b = Builder("NE", URL)
for d, cs in D.items():
    b.contest("State Senate", str(d), note="B-20: NE unicameral nonpartisan legislature; skipped in the analysis")
    for n, v in cs:
        if n.startswith("Write-In"): b.add("State Senate", str(d), "Write-In Scattering", "Write-In", "Write-In", v)
        else: b.add("State Senate", str(d), n, "Nonpartisan", "Independent/Nonpartisan", v)
rows, bad = b.write()
