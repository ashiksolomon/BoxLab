from datetime import datetime

import dukascopy_python as dk
from dukascopy_python.instruments import INSTRUMENT_FX_METALS_XAU_USD

print("Downloading...")

df = dk.fetch(
    instrument=INSTRUMENT_FX_METALS_XAU_USD,
    interval=dk.INTERVAL_MIN_15,
    offer_side=dk.OFFER_SIDE_BID,
    start=datetime(2025, 1, 1),
    end=datetime(2025, 1, 2),
)

print(df.head())
print(df.shape)