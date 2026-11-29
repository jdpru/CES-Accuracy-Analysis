import sys
f, a, b = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
pages = open(f, encoding='utf-8', errors='replace').read().split('\f')
for i in range(a, b+1):
    print(f"\n######## PDF PAGE {i} ########")
    print(pages[i-1])
