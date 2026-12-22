"""
phase-guard: Python middleware & decorator for AI agents to intercept loops and semantic drift.
"""
from .guard import PhaseGuard, PhaseLoopException

__all__ = ["PhaseGuard", "PhaseLoopException"]
__version__ = "0.1.0"