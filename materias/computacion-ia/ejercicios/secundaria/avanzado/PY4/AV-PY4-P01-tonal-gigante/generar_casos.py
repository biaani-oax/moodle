"""Genera casos/*.in y *.out de AV-PY4-P01 con semilla fija (siempre salen iguales).
La salida se calcula aquí con enteros de Python, independiente de las soluciones."""
import random
from pathlib import Path

C = Path(__file__).parent / "casos"
C.mkdir(exist_ok=True)


def escribe(nombre, ds):
    (C / f"{nombre}.in").write_text(f"{len(ds)}\n" + "\n".join(map(str, ds)) + "\n")
    (C / f"{nombre}.out").write_text("\n".join(f"{(d - 1) % 13 + 1} {(d - 1) % 20 + 1}" for d in ds) + "\n")


random.seed(4)
escribe("01-ejemplo", [1, 14, 21, 261])
escribe("02-un-ciclo", list(range(1, 261)))
escribe("03-orillas", [1, 2, 13, 20, 259, 260, 261, 520, 10**9, 2**31 - 1, 2**31, 2**31 + 1])
escribe("04-gigantes", [random.randint(1, 10**18) for _ in range(1000)] + [10**18])
escribe("05-muchos", [random.randint(1, 10**18) for _ in range(10000)])
