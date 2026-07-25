from abc import ABC, abstractmethod


class BaseProvider(ABC):

    @abstractmethod
    def download(self, symbol, timeframe, start, end):
        pass

    @abstractmethod
    def validate(self, df):
        pass