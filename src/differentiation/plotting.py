"""
# Phypy : differentiation.
src/differentiation/plotting.py
"""
from matplotlib import pyplot

from differentiation.structures import Real, RealSequence

def plot(x0: Real, dt: Real, ys: RealSequence, title: str = "") -> None:
    """
    Plot to `matplotlib`
    """
    (_, axes) = pyplot.subplots(1, 1)
    axes.plot([x0 + dt * i for i in range(len(ys))], ys)
    axes.set_title(title)
    axes.set_xlabel("x")
    axes.set_ylabel("y")


def show() -> None:
    pyplot.show()