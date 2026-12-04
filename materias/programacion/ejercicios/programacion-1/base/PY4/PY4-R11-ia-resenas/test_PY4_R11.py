"""Pruebas de PY4-R11. Usan modelos de mentiras: son deterministas y no necesitan internet ni GPU."""
import pytest


def modelo_falso(etiqueta, score):
    llamadas = []

    def modelo(texto):
        llamadas.append(texto)
        return [{"label": etiqueta, "score": score}]

    modelo.llamadas = llamadas
    return modelo


def test_positiva(mod):
    assert mod.opinion("¡Qué juegazo!", modelo_falso("POS", 0.97)) == "positiva"


def test_negativa(mod):
    assert mod.opinion("Se traba cada rato", modelo_falso("NEG", 0.88)) == "negativa"


def test_neutral_es_no_se(mod):
    assert mod.opinion("Está ok", modelo_falso("NEU", 0.70)) == "no sé"


@pytest.mark.parametrize("etiqueta", ["POS", "NEG"])
def test_poco_seguro_es_no_se(mod, etiqueta):
    assert mod.opinion("mmm", modelo_falso(etiqueta, 0.55)) == "no sé", "Si el score es menor que 0.6, regresa 'no sé'"


def test_justo_en_el_limite(mod):
    assert mod.opinion("bien", modelo_falso("POS", 0.6)) == "positiva"


def test_le_pasa_el_texto_al_modelo(mod):
    m = modelo_falso("POS", 0.9)
    mod.opinion("Me encantó el final", m)
    assert m.llamadas == ["Me encantó el final"], "Llama al modelo UNA vez, con el texto que recibiste"
