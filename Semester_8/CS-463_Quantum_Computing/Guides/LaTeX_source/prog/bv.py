from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator

def bernstein_vazirani(secret):          # secret like "1011"
    n = len(secret)
    qc = QuantumCircuit(n + 1, n)
    qc.x(n)                              # helper qubit in |1>
    qc.h(range(n + 1))
    for i, bit in enumerate(reversed(secret)):   # the oracle
        if bit == "1":
            qc.cx(i, n)
    qc.h(range(n))
    qc.measure(range(n), range(n))
    return qc

qc = bernstein_vazirani("1011")
print(AerSimulator().run(qc, shots=100).result().get_counts())
