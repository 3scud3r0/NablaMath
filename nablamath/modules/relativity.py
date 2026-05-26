"""Relativity APIs: lightweight formulas + legacy full report module."""

from __future__ import annotations

import math
from importlib import import_module


class RelativityBasics:
    @staticmethod
    def lorentz_gamma(beta: float) -> float:
        beta = float(beta)
        if abs(beta) >= 1.0:
            raise ValueError("beta must satisfy |beta| < 1")
        return 1.0 / math.sqrt(1.0 - beta * beta)

    @classmethod
    def time_dilation(cls, proper_time_s: float, beta: float) -> float:
        return cls.lorentz_gamma(beta) * proper_time_s


__all__ = ["RelativityBasics", "RelativityModule"]


def __getattr__(name: str):
    if name == "RelativityModule":
        mod = import_module("..core", __name__)
        return mod.RelativityModule
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
