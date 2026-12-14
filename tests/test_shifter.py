"""Check the oracle and diffuser against their mathematical operators."""

import unittest

import numpy as np
from qiskit import QuantumCircuit
from qiskit.quantum_info import Operator

from grover_search.shifter import diffuser, phase_oracle


class ShifterTest(unittest.TestCase):
    def test_oracle_changes_only_marked_phases(self) -> None:
        cases = [(1, ["0"]), (2, []), (2, ["01", "11"]), (3, ["010", "101"])]
        for num_qubits, marked_states in cases:
            with self.subTest(num_qubits=num_qubits, marked_states=marked_states):
                circuit = QuantumCircuit(num_qubits)
                phase_oracle(num_qubits, marked_states, circuit)

                diagonal = np.ones(2**num_qubits)
                for label in marked_states:
                    diagonal[int(label, 2)] = -1
                np.testing.assert_allclose(
                    Operator(circuit).data, np.diag(diagonal), rtol=0, atol=1e-12
                )

    def test_diffuser_reflects_about_uniform_state(self) -> None:
        for num_qubits in (1, 2, 3):
            with self.subTest(num_qubits=num_qubits):
                circuit = QuantumCircuit(num_qubits)
                diffuser(circuit)

                size = 2**num_qubits
                uniform = np.full(size, 1 / np.sqrt(size))
                expected = 2 * np.outer(uniform, uniform) - np.eye(size)
                np.testing.assert_allclose(
                    Operator(circuit).data, expected, rtol=0, atol=1e-12
                )
