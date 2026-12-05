"""Pruebas de XX-R01. Reglas para escribir pruebas Biaani:
1. Los ejemplos del enunciado van primero (el alumno los reconoce).
2. Al menos un caso de orilla (cero, vacío, el límite).
3. Al menos una prueba que no se pueda pasar "a mano" (muchos valores o una propiedad).
4. El mensaje del assert dice qué revisar, en lenguaje del alumno.
5. Nombre del archivo único: test_<ID con guiones bajos>.py
"""
import pytest


def test_ejemplo(mod):
    assert mod.nombre_funcion(2, 3) == 5


def test_orilla_cero(mod):
    assert mod.nombre_funcion(0, 0) == 0


@pytest.mark.parametrize("a, b", [(1, 1), (10, -3), (100, 250)])
def test_varios(mod, a, b):
    assert mod.nombre_funcion(a, b) == a + b, "¿Estás regresando (return) la suma?"
