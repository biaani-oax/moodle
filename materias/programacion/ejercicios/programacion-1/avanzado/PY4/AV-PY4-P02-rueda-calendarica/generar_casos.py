"""Genera casos/*.in y *.out de AV-PY4-P02 con semilla fija. La salida usa math.lcm (independiente)."""
import math
import random
from pathlib import Path

C = Path(__file__).parent / "casos"
C.mkdir(exist_ok=True)
random.seed(52)
casos = [(260, 365), (1, 1), (7, 7), (12, 18), (13, 20), (10**9, 10**9 - 1), (999999937, 999999929), (10**9, 1)]
casos += [(random.randint(1, 10**9), random.randint(1, 10**9)) for _ in range(6)]
for i, (a, b) in enumerate(casos, 1):
    (C / f"{i:02d}.in").write_text(f"{a} {b}\n")
    (C / f"{i:02d}.out").write_text(f"{math.lcm(a, b)}\n")
