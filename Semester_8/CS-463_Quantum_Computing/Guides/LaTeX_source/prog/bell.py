from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector
from qiskit_aer import AerSimulator

qc = QuantumCircuit(2)
qc.h(0)                      # superposition of qubit 0
qc.cx(0, 1)                  # entangle: qubit 1 follows qubit 0
print(Statevector(qc).draw("text"))

qc.measure_all()
result = AerSimulator(seed_simulator=1).run(qc, shots=1000).result()
print(dict(sorted(result.get_counts().items())))
