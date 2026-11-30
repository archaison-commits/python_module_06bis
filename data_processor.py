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
        pass
        
    def output(self) -> tuple[int, str]:
        try:
            item = self.data.pop(0)
            pair: tuple[int, str]= (self.rank, item)
            self.rank += 1
            return pair
        except IndexError:
            raise IndexError(f"Got exception: Improper numeric data")
        




class NumericProcessor(DataProcessor):

    def __init__(self) -> None:
        super().__init__()

    def validate(self, data: Any) -> bool:
        if isinstance(data, list) and not data:
            return False
        if isinstance(data, list):
            num_list: bool = all(isinstance(item, (int, float)) for item in data)
            return num_list
        if isinstance(data, (int, float)):
            return True
        return False
              

    def ingest(self, data: Any) -> None:
        if not self.validate(data):
            raise ValueError(f"Got exception: Improper data")
        if isinstance(data, (list)):
            for item in data:
                self.data.append(str(item))
        else:
            self.data.append(str(data))



class TextProcessor(DataProcessor):


class LogProcessor(DataProcessor):


if __name__ == "__main__":

