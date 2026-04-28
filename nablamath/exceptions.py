"""Custom exceptions for NablaMath."""


class NablaMathError(Exception):
    """Base exception for all package-level errors."""


class OptionalDependencyError(NablaMathError):
    """Raised when an optional dependency is required but unavailable."""
