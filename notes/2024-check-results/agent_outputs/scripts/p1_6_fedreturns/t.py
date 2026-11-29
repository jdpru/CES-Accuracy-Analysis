import sys; sys.path.insert(0,sys.argv[1]); from std import *
d=std_all(); print(d.groupby("src").size()); t=turnout24(); print(len(t), t.head(3)); print(fec().head(2))
