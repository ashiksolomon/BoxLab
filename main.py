from app.config_loader import ConfigLoader
from app.core.logger import BoxLogger
from app.data.loader import DataCenter

def banner():

    print()

    print("=" * 60)
    print("               BOXLAB v0.1.0")
    print("      Quantitative Research Platform")
    print("=" * 60)


def main():
    dc = DataCenter()
    dc.info()

    log = BoxLogger()

    banner()

    log.info("Loading configuration...")

    config = ConfigLoader().load()

    log.info("Configuration loaded")

    print()

    print(f"Project : {config['project']['name']}")
    print(f"Version : {config['project']['version']}")

    print()

    print(f"Symbol : {config['market']['symbol']}")
    print(f"Timeframe : {config['market']['timeframe']}")

    print()

    print(f"Backtest : {config['data']['start']} -> {config['data']['end']}")

    print()

    print("System Ready ✔")


if __name__ == "__main__":
    main()