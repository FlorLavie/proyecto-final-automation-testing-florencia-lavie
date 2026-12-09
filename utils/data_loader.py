"""Lectura de datos de prueba desde archivos externos (JSON y CSV)."""
import csv
import json
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent.parent / "data"


def load_json(filename):
    """Devuelve el contenido de data/<filename> como objeto Python."""
    with open(DATA_DIR / filename, encoding="utf-8") as f:
        return json.load(f)


def load_csv(filename):
    """Devuelve las filas de data/<filename> como lista de diccionarios."""
    with open(DATA_DIR / filename, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))
