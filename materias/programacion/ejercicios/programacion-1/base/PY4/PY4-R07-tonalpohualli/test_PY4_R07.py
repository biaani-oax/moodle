"""Pruebas de PY4-R07. El fixture `mod` viene de ../conftest.py."""
def test_primer_dia(mod):
    assert mod.fecha_tonal(1) == (1, "Cipactli")


def test_dia_13(mod):
    assert mod.fecha_tonal(13) == (13, "Ácatl")


def test_dia_14(mod):
    assert mod.fecha_tonal(14) == (1, "Océlotl")


def test_dia_21(mod):
    assert mod.fecha_tonal(21) == (8, "Cipactli")


def test_da_la_vuelta_en_260(mod):
    assert mod.fecha_tonal(261) == mod.fecha_tonal(1)
    assert mod.fecha_tonal(260) == (13, "Xóchitl")


def test_260_fechas_distintas(mod):
    assert len({mod.fecha_tonal(d) for d in range(1, 261)}) == 260
