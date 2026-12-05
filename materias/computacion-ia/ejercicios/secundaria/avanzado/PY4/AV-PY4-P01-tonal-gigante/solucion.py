"""AV-PY4-P01 · Tonal gigante: solución de referencia en Python."""
import sys


def fecha(d):
    return (d - 1) % 13 + 1, (d - 1) % 20 + 1


def main():
    datos = sys.stdin.read().split()
    t = int(datos[0])
    salida = []
    for i in range(1, t + 1):
        numero, signo = fecha(int(datos[i]))
        salida.append(f"{numero} {signo}")
    print("\n".join(salida))


main()
