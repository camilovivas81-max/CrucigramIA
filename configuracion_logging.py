
import logging
from pathlib import Path


def configurar_logging():
    carpeta_logs = Path("logs")
    carpeta_logs.mkdir(exist_ok=True)

    ruta_log = carpeta_logs / "crucigrama.log"

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s",
        handlers=[
            logging.FileHandler(ruta_log, encoding="utf-8"),
            logging.StreamHandler()
        ],
        force=True
    )

    logging.info("Sistema CrucigramIA iniciado.")
