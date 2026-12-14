import qiskit
"""Gate-level phase oracles for marked computational basis states."""

import math
import numpy as np
from qiskit import QuantumCircuit


def phase_oracle(num_qbits: int, m_states: list[str], circuit: QuantumCircuit) -> None:
    """Flip the phase of each marked state, with qubit 0 at the right of its label."""

    for state in m_states:
        zero_qubits = [qbit for qbit, bit in enumerate(reversed(state)) if bit == "0"]

        for qbit in zero_qubits:
            circuit.x(qbit)

        if num_qbits == 1:
            circuit.z(0)
        elif num_qbits == 2:
            circuit.cz(0, 1)
        else:
            circuit.mcp(np.pi, list(range(num_qbits - 1)), num_qbits - 1)

        for qbit in zero_qubits:
            circuit.x(qbit)


def diffuser(circuit: qiskit.QuantumCircuit) -> None:
    qbits = circuit.num_qubits

    for bit in range(qbits):
        circuit.h(bit)

    phase_oracle(qbits, ["0" * qbits], circuit)

    for bit in range(qbits):
        circuit.h(bit)

    circuit.global_phase += math.pi