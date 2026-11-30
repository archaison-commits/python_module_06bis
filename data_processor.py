#!/usr/bin/env python3

from abc import ABC, abstractmethod
from typing import Any

class DataProcessor(ABC):

    @abstractmethod
    def validate(self, data: Any) -> bool:
        pass

    def ingest(self, data: Any) -> None:
        pass

    def output(self) -> tuple[int, str]:
        pass



class NumericProcessor(DataProcessor):

    def


class TextProcessor(DataProcessor):


class LogProcessor(DataProcessor):


if __name__ == "__main__":

