from app.data.providers.dukascopy_provider import DukascopyProvider

provider = DukascopyProvider()

df = provider.download()

print(df.head())

print(df.shape)