"""AV-PY4-P02 · Rueda calendárica: solución de referencia en Python."""


def mcd(a, b):
    return a if b == 0 else mcd(b, a % b)


def mcm(a, b):
    return a // mcd(a, b) * b


a, b = map(int, input().split())
print(mcm(a, b))
