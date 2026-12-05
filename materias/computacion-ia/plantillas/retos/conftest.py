"""Pruebas de los retos Biaani: decide qué archivo se califica.

- Alumno (por defecto): se prueba `alumno.py` de la carpeta del reto.
- Edgardo: `BIAANI_MODO=ref` prueba `solucion.py` (lo hace solo `scripts/verificar.py --ref`).

Cada prueba recibe el fixture `mod`, que es el archivo ya cargado:
    def test_algo(mod):
        assert mod.precio_total(2, 30) == 60
"""
import importlib.util
import os

import pytest


@pytest.fixture
def mod(request):
    carpeta = request.path.parent
    nombre = "solucion.py" if os.environ.get("BIAANI_MODO") == "ref" else "alumno.py"
    ruta = carpeta / nombre
    spec = importlib.util.spec_from_file_location(f"{carpeta.name}_{ruta.stem}", ruta)
    modulo = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(modulo)
    return modulo
