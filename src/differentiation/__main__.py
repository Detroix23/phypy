"""
# Phypy : differentiation.
src/differentiation/__main__.py
"""
import numpy
from differentiation.structures import RealMatrix, real, constant, matrix_get_column, polynomial
from differentiation import euler, plotting

def main() -> None:
    """
    Phypy differentiation entry-point.
    """    
    print("# Phypy : differentiation.")

    s1: RealMatrix = euler.solve(
        de=[
            polynomial(numpy.array([1])), 
            lambda x: numpy.absolute(x), 
            polynomial(numpy.array([1, -1]))
        ],
        x0=real(-15),
        p=300,
        dt=real(0.1),
        df0dt=numpy.array(list(map(real, [1.0, 3.0])))
    )
    print("## Results.")

    print("Final matrix : ")
    print(s1[1:5])
    print("  ...  ")
    print(s1[-5:])

    plotting.plot(real(-15), real(0.1), matrix_get_column(s1, -1))
    plotting.show()
    

main()