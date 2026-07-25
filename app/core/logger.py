from pathlib import Path
from loguru import logger

Path("logs").mkdir(exist_ok=True)

logger.remove()

logger.add(
    "logs/boxlab.log",
    rotation="5 MB",
    retention=10,
    level="INFO",
    format="{time:YYYY-MM-DD HH:mm:ss} | {level} | {message}",
)


class BoxLogger:
    def __init__(self):
        self.logger = logger

    def info(self, message):
        self.logger.info(message)

    def warning(self, message):
        self.logger.warning(message)

    def error(self, message):
        self.logger.error(message)