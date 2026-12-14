"""Check that the research package is importable during test discovery."""

import importlib
import unittest
import math
from grover_search import probability




class PackageImportTest(unittest.TestCase):
    def test_import_grover_search(self) -> None:
        self.assertEqual(importlib.import_module("grover_search").__name__, "grover_search")

    