"""
# Phypy : differentiation.
src/differentiation/structures.py
"""
from collections.abc import Callable, Sequence
from typing import TypeVar

import numpy

TRY_EXCEPT_TYPE = TypeVar("TRY_EXCEPT_TYPE")
def try_except[TRY_EXCEPT_TYPE](
    success: Callable[[], TRY_EXCEPT_TYPE],
    failure: Callable[[Exception], TRY_EXCEPT_TYPE],
    exceptions: Sequence[type[
        Exception 
        | BaseException 
    ]],
) -> TRY_EXCEPT_TYPE:
    """
    Expressive `try-except`.
    """
    try:
        return success()
    except tuple(exceptions) as received:  # type: ignore
        return failure(received)    # type: ignore

Real = numpy.float64
def real(x: Real | float) -> Real:
    return numpy.float64(x)

RealFunction = Callable[[Real], Real]
RealSequence = numpy.ndarray[tuple[int], numpy.dtype[Real]]
RealMatrix = numpy.ndarray[tuple[int, int], numpy.dtype[Real]]

DifferentialEquation = list[RealFunction]
""" 
**Type** : Differential equation characterized by its non-constant coefficients. 

*Example* :
- ODE : 
```python
[lambda x: x, lambda x: x * x + 1, lambda _: 0]
``` 
  maps to
```
(E) : xy′(x) + (x²+1)y(x) = 0
```
""" 

def constant(x: Real | float) -> RealFunction:
    """ Creates a constant function returning `x`. """
    return lambda _: real(x)

def polynomial(a: RealSequence) -> RealFunction:
    """ 
    Polynomial function factory 
    
    **Order** : highest degree coefficient to the lest.
    """
    return lambda x: sum(
        [a[i] * (x ** (len(a) - i)) for i in range(len(a))],
        start=real(0),
    )

def matrix_get_column(m: RealMatrix, j: int) -> RealSequence:
    return numpy.array([m[i][j] for i in range(len(m))])

def get_else(a: RealSequence, i: int, default: Real) -> Real:
    return try_except(
        success=lambda: a[i],
        failure=lambda _: default,
        exceptions=[IndexError],
    )
