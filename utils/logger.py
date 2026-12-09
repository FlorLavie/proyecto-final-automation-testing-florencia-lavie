"""Logger compartido. La salida (consola y reports/test.log) se configura en pytest.ini."""
import logging


def get_logger(name):
    return logging.getLogger(name)
