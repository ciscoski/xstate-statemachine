"""
Type definitions for the state machine implementation.

This module contains all common types, type variables, and generic type definitions
used throughout the state machine implementation.
"""
from typing import Any, Dict, Literal, TypeVar, TypedDict

class ContextBase(TypedDict):
    """Base Context type for state machines.
    
    This is a base TypedDict that can be extended by concrete implementations.
    """
    pass

TContext = TypeVar("TContext", bound=ContextBase)
TEvent = TypeVar("TEvent", bound=Dict[str, Any])

# Define a specific type for state types for clarity and reuse.
StateType = Literal["atomic", "compound", "parallel", "final"]