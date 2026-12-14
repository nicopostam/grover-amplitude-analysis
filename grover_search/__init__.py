"""Reusable modules for generalized Grover search research."""
import math 
import numpy as np

def probability(qbits: int, m_states: int, iter: int) -> float:
    b_states = math.pow(2, qbits)
    if m_states == b_states:
        return 1
    elif m_states == 0:
        return 0
    else:
        theta = np.arcsin(math.sqrt(m_states / b_states))
        return math.sin((2 * iter + 1) * theta) ** 2

