import math


def solve(a, b, c):
    for v in (a, b, c):
        if isinstance(v, bool) or not isinstance(v, (int, float)):
            raise TypeError("Les coefficients doivent être des nombres.")

    if a == 0:
        if b != 0:
            return (-c / b,)
        if c != 0:
            return ()
        raise ValueError("Infinité de solutions.")

    delta = b * b - 4 * a * c
    if delta < 0:
        return ()
    if delta == 0:
        return (-b / (2 * a),)

    racine = math.sqrt(delta)
    
    return tuple(sorted(((-b - racine) / (2 * a), (-b + racine) / (2 * a))))