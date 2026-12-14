from qiskit import QuantumCircuit

from .shifter import diffuser, phase_oracle

def gen_circuit(num_qbits: int, marked_states: list[str], iterations: int) -> QuantumCircuit:
    grover_circuit = QuantumCircuit(num_qbits)

    for qbit in range(num_qbits):
        grover_circuit.h(qbit)

    for _ in range(iterations):
        phase_oracle(num_qbits, marked_states, grover_circuit)
        diffuser(grover_circuit)

    return grover_circuit
