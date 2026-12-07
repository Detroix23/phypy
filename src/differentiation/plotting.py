"""
# Phypy : differentiation.
src/differentiation/plotting.py
"""
from matplotlib import pyplot

from differentiation.structures import Real, RealSequence

Figure = pyplot.Figure  # type: ignore
Axes = pyplot.Axes  # type: ignore
Line2D = pyplot.Line2D # type: ignore

class Plot:
    figure: Figure
    axes: Axes
    graph: Line2D
    title: str
    label_x: str
    label_y: str

    def __init__(
        self,
        title: str = "",
        label_x: str = "x",
        label_y: str = "y",
    ) -> None:
        figure, axes = pyplot.subplots(1, 1)
        self.figure = figure
        self.axes = axes
        self.graph = self.axes.plot([], [])[0]
        self.title = title
        self.label_x = label_x
        self.label_y = label_y

        self.axes.set_title(self.title)
        self.axes.set_xlabel(self.label_x)
        self.axes.set_ylabel(self.label_y)

    def append_plot(
        self, 
        xs: RealSequence,
        ys: RealSequence, 
    ) -> None:
        """
        Append `matplotlib` plot line.
        """
        self.graph.set_data(xs, ys)

    def plot(self, x0: Real, dt: Real, ys: RealSequence) -> None:
        self.axes.plot([x0 + dt * i for i in range(len(ys))], ys)

def plot(x0: Real, dt: Real, ys: RealSequence, title: str = "") -> None:
    """
    Plot to `matplotlib`
    """
    (_, axes) = pyplot.subplots(1, 1)
    axes.plot([x0 + dt * i for i in range(len(ys))], ys)
    axes.set_title(title)
    axes.set_xlabel("x")
    axes.set_ylabel("y")

def pause(t: float) -> None:
    pyplot.pause(t)

def show() -> None:
    pyplot.show()