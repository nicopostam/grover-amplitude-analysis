
from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector

circuit = QuantumCircuit(2)

circuit.h(0)
circuit.cx(0, 1)

state = Statevector.from_instruction(circuit)

print(circuit.draw())
print(state)
print(state.probabilities_dict())

