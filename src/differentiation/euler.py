"""
# Phypy : differentiation.
src/differentiation/euler.py
"""
import numpy
from differentiation.structures import (
    Real, RealSequence, RealMatrix, DifferentialEquation, 
    get_else, real
)

def solve(
    de: DifferentialEquation, 
    x0: Real, 
    p: int, 
    dt: Real, 
    df0dt: RealSequence,
) -> RealMatrix:
    """
    Use Euler method to solve the given differential equation of order `i`.
    
    **Parameters** :
    - `de`: `DifferentialEquation` :
        - count : `i`
        - order : `de[0]f⁽ⁱ⁾ = de[1]f⁽ⁱ⁻¹⁾ + de[2]f₀⁽ⁱ⁻¹⁾ + ... + de[i-1]f₀ + de[i]`
    - `p` : `int`, samples count
    - `dt` : `Real`, step size
    - `df0dt` : `RealSequence`, initial conditions
        - count : `i - 1`
        - order : `[f₀⁽ⁱ⁾, f₀⁽ⁱ⁻¹⁾, ..., f₀′, f₀]`

    **Method** :
    1. Set the equation : 
    ```
    f⁽ⁱ⁾ = (de[i-1]/de[i]) f⁽ⁱ⁻¹⁾ + ... + (de[2]/de[i]) f′ + (de[1]/de[i]) f + de[0]/de[i]
    ```
    """
    n: int = len(de)
    dfdts: RealMatrix = numpy.zeros((p, n - 1), dtype=Real)
    dfdts[0] = df0dt.copy() 
 
    for i in range(p - 1):
        # print(f"\n- i={i}")
        # print(dfdts)

        # Last derivative.
        dfdts[i][0] = sum(
            (de[j](x0 + i * dt) / de[0](x0 + i * dt)) * get_else(dfdts[i], j, real(1))
            for j in range(1, n)
        )
        # print(f"dfdts[i][0]={dfdts[i][0]}")

        # Next sub-derivatives.
        for j in range(n - 2):
            dfdts[i + 1][j - 1] = dfdts[i][j - 1] + dt * dfdts[i][j]

    return dfdts
