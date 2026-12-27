import sys
for line in sys.stdin:                 # one line = one record
    for word in line.lower().split():
        print(word, 1, sep="\t")
