a <- c("Demitroula Kouzounas","Eduardo Heredia-Quintana","Liam Keel","Elad Gross","Michael Ramone","Mike Sapraicone","John B. McCuskey","Destiny Scott Wells","Spencer Cox","Kamala Harris")
b <- c("DEMI KOUZOUNAS","EDUARDO QUINTANA","Miscellaneous","Elad Jonathan Gross","Mike Ramone","MIKE SAPRAICONE","John \"JB\" McCuskey","Destiny Wells","Spencer J. Cox","KAMALA D. HARRIS")
print(data.frame(a,b,jw=round(stringdist::stringdist(tolower(a),tolower(b),method="jw"),4)))
