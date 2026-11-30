#!/usr/bin/env python3

from abc import ABC, abstractmethod
from typing import Any

class DataProcessor(ABC):

    def __init__(self) -> None:
        self.data: list[str] = []
        self.rank: int = 0
    
    @abstractmethod
    def validate(self, data: Any) -> bool:
        pass

    def ingest(self, data: Any) -> None:
        if not self.validate(data):
            raise ValueError
        self.data.append(data)
        
    def output(self) -> tuple[int, str]:
        try:
            item = self.data.pop(0)
            pair: tuple[int, str]= (self.rank, item)
            self.rank += 1
            return pair
        except IndexError as e:
            print(f"Got exception: Improper numeric data")
            raise
        




class NumericProcessor(DataProcessor):

    def __init__(self) -> None:
        super().__init__()

    def validate(self, data: Any) -> bool:
        return isinstance(data, (int, float))



class TextProcessor(DataProcessor):


class LogProcessor(DataProcessor):


if __name__ == "__main__":

