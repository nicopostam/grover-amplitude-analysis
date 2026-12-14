"""Compare the full Grover circuit with hand calculations and theory."""

import unittest

import numpy as np
from qiskit.quantum_info import Statevector

from grover_search import probability, grover
from grover_search.grover import gen_circuit


class GroverCircuitTest(unittest.TestCase):

    def test_zero_iterations_prepare_uniform_state(self) -> None:

        state = Statevector.from_instruction(gen_circuit(2, ["11"], 0))

        np.testing.assert_allclose(state.data, [0.5] * 4, rtol=0, atol=1e-12)

    def test_one_iteration_finds_one_of_four(self) -> None:

        state = Statevector.from_instruction(gen_circuit(2, ["11"], 1))

        np.testing.assert_allclose(state.data, [0, 0, 0, 1], rtol=0, atol=1e-12)

    def test_success_matches_theory_for_multiple_iterations(self) -> None:
        num_qbits = 3

        for marked_states in ([], ["011", "110"], ["000", "010", "111"]):
            indices = [int(label, 2) for label in marked_states]

            for iterations in (0, 1, 2, 5):
                with self.subTest(marked_states=marked_states, iterations=iterations):

                    circuit = gen_circuit(num_qbits, marked_states, iterations)
                    probabilities = Statevector.from_instruction(circuit).probabilities()
                    actual = probabilities[indices].sum()
                    expected = probability(num_qbits, len(marked_states), iterations)
                    self.assertAlmostEqual(actual, expected, delta=1e-12)
