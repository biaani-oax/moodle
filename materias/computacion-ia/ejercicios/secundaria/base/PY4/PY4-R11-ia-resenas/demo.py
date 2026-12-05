"""Conecta tu función opinion() con un modelo real de Hugging Face (no es parte de la calificación).

Requiere:  pip install transformers torch
Modelo:    pysentimiento/robertuito-sentiment-analysis (español; etiquetas POS, NEG y NEU) ⚠️ revisar licencia y
           tamaño antes de usarlo en clase. La primera vez se descarga (cientos de MB).
"""
from transformers import pipeline

from alumno import opinion

modelo = pipeline("text-classification", model="pysentimiento/robertuito-sentiment-analysis")
for resena in ["¡Qué juegazo, lo volvería a jugar!", "Se traba cada rato, no lo compren", "Está ok"]:
    print(f"{resena!r:45} → {opinion(resena, modelo)}")
