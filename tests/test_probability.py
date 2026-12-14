import unittest

from grover_search import probability


class ProbabilityTest(unittest.TestCase):
    def test_zero_iterations(self) -> None:
        actual = probability(2, 1, 0)
        self.assertAlmostEqual(actual, 0.25, delta=1e-12)