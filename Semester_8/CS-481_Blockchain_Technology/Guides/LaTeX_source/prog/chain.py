import hashlib

def h(text): return hashlib.sha256(text.encode()).hexdigest()

def mine(prev, data, zeros=4):
    nonce = 0
    while True:                                   # try, try, try
        x = h(f"{prev}|{data}|{nonce}")
        if x.startswith("0" * zeros): return nonce, x
        nonce += 1

prev = "0" * 64
chain = []
for data in ["A pays B 5", "B pays C 2", "C pays A 1"]:
    nonce, x = mine(prev, data)
    chain.append([prev, data, nonce, x]); prev = x
    print(f"{data}: nonce {nonce:6d}  hash {x[:16]}...")

def valid(chain):
    prev = "0" * 64
    for i, (p, d, n, x) in enumerate(chain):
        if p != prev or h(f"{p}|{d}|{n}") != x or x[:4] != "0000":
            return f"broken at block {i + 1}"
        prev = x
    return "valid"

print("chain:", valid(chain))
chain[1][1] = "B pays C 200"                      # the fraud
print("after the change:", valid(chain))
