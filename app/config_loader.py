import yaml
from pathlib import Path


class ConfigLoader:
    def __init__(self):
        self.config_path = Path("config/settings.yaml")

    def load(self):
        with open(self.config_path, "r") as file:
            return yaml.safe_load(file)