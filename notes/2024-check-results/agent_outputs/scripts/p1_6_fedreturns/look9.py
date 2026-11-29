import sys; sys.path.insert(0,sys.argv[1]); from load import *
pd.set_option("display.width",260); pd.set_option("display.max_rows",600); pd.set_option("display.max_columns",30); pd.set_option("display.max_colwidth",50)
g=gov(); print(g.dtypes); print(g.drop(columns=["source"]).to_string()); print(g.groupby("state").source.unique().to_string())
