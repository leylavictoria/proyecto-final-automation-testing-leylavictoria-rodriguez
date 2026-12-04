import datetime
import logging
import os

CARPETA_LOGS = os.path.join(os.path.dirname(os.path.dirname(__file__)), "logs")
_configurado = False


def _configurar():
    """Configura una sola vez el logger base que escribe en logs/."""
    global _configurado
    if _configurado:
        return

    os.makedirs(CARPETA_LOGS, exist_ok=True)
    fecha = datetime.datetime.now().strftime("%Y%m%d")
    archivo = logging.FileHandler(
        os.path.join(CARPETA_LOGS, f"ejecucion_{fecha}.log"), encoding="utf-8"
    )
    archivo.setFormatter(
        logging.Formatter("%(asctime)s | %(levelname)s | %(name)s | %(message)s")
    )

    base = logging.getLogger("framework")
    base.setLevel(logging.INFO)
    base.addHandler(archivo)
    _configurado = True


def get_logger(nombre):
    """Devuelve un logger hijo del logger base del framework."""
    _configurar()
    return logging.getLogger(f"framework.{nombre}")