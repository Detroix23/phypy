"""
# Phypy : differentiation.
src/differentiation/__main__.py
"""
import numpy

from differentiation import euler, plotting
from differentiation.structures import constant, real


def main() -> None:
    """
    Phypy differentiation entry-point.
    """    
    print("# Phypy : differentiation.")

    '''
    euler.Euler(
        de=[
            polynomial(numpy.array([1])), 
            lambda x: numpy.absolute(x), 
            polynomial(numpy.array([1, -1]))
        ],
        x0=real(-15),
        p=300,
        dt=real(0.1),
        df0dt=numpy.array(list(map(real, [1.0, 3.0])))
    ).solve().plot()
    '''
    
    euler.Euler(
        de=[constant(real(2)), constant(real(2)), constant(real(-5)), constant(real(0))],
        x0=real(-15),
        p=300,
        dt=real(0.1),
        df0dt=numpy.array(list(map(real, [2.0, 2.0])))
    ).solve().plot_all()
    
    plotting.show()

main()
