import numpy as np

def expected_value_discrete(x: list, p: list) -> float:

    # float
    sum = 0
    for i in range(len(x)):
        sum += x[i] * p[i]

    return sum
    # Write code here
    pass