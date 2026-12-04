import csv
import json
import os

RUTA_DATA = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data")


def leer_csv(nombre_archivo):
    """Lee un CSV de la carpeta data/ y devuelve una lista de diccionarios."""
    ruta = os.path.join(RUTA_DATA, nombre_archivo)
    with open(ruta, newline="", encoding="utf-8") as archivo:
        return list(csv.DictReader(archivo))


def leer_json(nombre_archivo):
    """Lee un JSON de la carpeta data/ y devuelve su contenido."""
    ruta = os.path.join(RUTA_DATA, nombre_archivo)
    with open(ruta, encoding="utf-8") as archivo:
        return json.load(archivo)