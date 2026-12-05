import qiskit
"""Gate-level phase oracles for marked computational basis states."""

import math

from qiskit import QuantumCircuit


def phase_oracle(num_qbits: int, m_states: list[str]) -> QuantumCircuit:
    """Flip the phase of each marked state, with qubit 0 at the right of its label."""
    circuit = QuantumCircuit(num_qbits)

    for state in m_states:
        zero_qubits = [qubit for qubit, bit in enumerate(reversed(state)) if bit == "0"]

        # Map the marked label to all ones, apply the phase, and undo the mapping.
        for qbit in zero_qubits:
            circuit.x(qbit)

        if num_qbits == 1:
            circuit.z(0)
        elif num_qbits == 2:
            circuit.cz(0, 1)
        else:
            circuit.mcp(math.pi, list(range(num_qbits - 1)), num_qbits - 1)

        for qbit in zero_qubits:
            circuit.x(qbit)

    return circuit