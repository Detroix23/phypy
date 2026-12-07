"""
# Phypy : differentiation.
src/differentiation/euler.py
"""
from typing import Self

import numpy

from differentiation import plotting
from differentiation.structures import (
    DifferentialEquation,
    Real,
    RealMatrix,
    RealSequence,
    get_else,
    matrix_get_column,
    real,
)


class Euler:
    """
    Use Euler method to solve the given differential equation of order `i`.
    
    **Parameters** :
    - `de`: `DifferentialEquation` :
        - count : `i`
        - order : `de[0]f⁽ⁱ⁾ = de[1]f⁽ⁱ⁻¹⁾ + de[2]f₀⁽ⁱ⁻¹⁾ + ... + de[i-1]f₀ + de[i]`
    - `p` : `int`, samples count
    - `dt` : `Real`, step size
    - `df0dt` : `RealSequence`, initial `i - 2` conditions
        - count : `i - 1`
        - order : `[f₀⁽ⁱ⁻¹⁾, ..., f₀′, f₀]`

    **Method** :
    Set the equation : 
    ```
    f⁽ⁱ⁾ = (de[i-1]/de[i]) f⁽ⁱ⁻¹⁾ + ... + (de[2]/de[i]) f′ + (de[1]/de[i]) f + de[0]/de[i]
    ```
    """
    de: DifferentialEquation
    n: int
    x0: Real
    p: int
    dt: Real
    dfdts: RealMatrix
    plot: plotting.Plot

    def __init__(
        self,
        de: DifferentialEquation,
        x0: Real,
        p: int,
        dt: Real,
        df0dt: RealSequence,
        title: str = ""
    ) -> None:
        self.de = de
        self.n = len(de)
        self.x0 = x0
        self.p = p
        self.dt = dt
        self.dfdts = numpy.zeros((p, self.n - 1), dtype=Real)
        self.dfdts[0] = numpy.concatenate([numpy.array([0.0]), df0dt])
        self.i = 0        
        self.plot = plotting.Plot(title, "x", "y")

    def get_results(self) -> RealMatrix:
        return self.dfdts

    def step(self) -> Self:
        """
        Solves the next step of the equation and update it`self`.
        """
        # print(f"\n- i={i}")
        # print(dfdts)
        return self.update_last_derivative(
            ).cascade_previous_derivatives(
            ).increment_iteration()

    def update_last_derivative(self) -> Self:
        """
        Computes the last derivative `f⁽ⁱ⁾` by 
        summing al the application of all the previous derivatives. 
        ```
        f⁽ⁱ⁾ = (de[i-1]/de[i]) f⁽ⁱ⁻¹⁾ + ... + (de[2]/de[i]) f′ + (de[1]/de[i]) f + de[0]/de[i]
        ```
        """
        self.dfdts[self.i][0] = sum(
            (
                self.de[j](self.x0 + self.i * self.dt) 
                / self.de[0](self.x0 + self.i * self.dt)
            ) * get_else(self.dfdts[self.i], j, real(1))
            for j in range(1, self.n)
        )
        # print(f"dfdts[i][0]={dfdts[i][0]}")
        return self

    def cascade_previous_derivatives(self) -> Self:
        r"""
        Compute the next sub-derivatives.
        ```
        |J\I| 0    | 1    |
        | 0 | f'_0 | f'_1 |
        | 1 | f_0  | f_1  |
        ```
        """
        for j in range(self.n - 2):
            self.dfdts[self.i + 1][j + 1] = (
                self.dfdts[self.i][j + 1] 
                + self.dt * self.dfdts[self.i][j]
            )
        return self

    def increment_iteration(self) -> Self:
        self.i += 1
        return self

    def solve(self) -> Self:
        """
        Solve the equation to its full bounds extent and update it`self`.

        Calls `Euler.step`.
        """
        while self.i < self.p - 1:
            self.step()

        return self

    def plot_all(self) -> Self:
        print(f"## Results{' of ' + self.plot.title if self.plot.title else ''}.")    
        self.plot.plot(
            self.x0, 
            self.dt, 
            matrix_get_column(self.dfdts, -1), 
        )  
        return self
    