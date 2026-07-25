from datetime import datetime
from pathlib import Path

import dukascopy_python as dk
from dukascopy_python.instruments import (
    INSTRUMENT_FX_METALS_XAU_USD,
)

from app.core.logger import BoxLogger


class DukascopyProvider:

    def __init__(self):

        self.log = BoxLogger()

        self.output = Path("market_data/raw")
        self.output.mkdir(parents=True, exist_ok=True)

    def download(self):

        self.log.info("Downloading XAUUSD M15...")

        df = dk.fetch(
            instrument=INSTRUMENT_FX_METALS_XAU_USD,
            interval=dk.INTERVAL_MIN_15,
            offer_side=dk.OFFER_SIDE_BID,
            start=datetime(2025, 1, 1),
            end=datetime(2025, 1, 2),
        )

        filename = self.output / "XAUUSD_M15.csv"

        df.to_csv(filename)

        self.log.info(f"Saved -> {filename}")

        return df