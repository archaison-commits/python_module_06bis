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

    @abstractmethod
    def ingest(self, data: Any) -> None:
        pass

    def output(self) -> tuple[int, str]:
        try:
            item = self.data.pop(0)
            pair: tuple[int, str]= (self.rank, item)
            self.rank += 1
            return pair
        except IndexError:
            raise IndexError("Index error")


class NumericProcessor(DataProcessor):
    def __init__(self) -> None:
        super().__init__()

    def validate(self, data: Any) -> bool:
        if isinstance(data, list) and not data:
            return True
        if isinstance(data, list):
            num_list: bool = all(isinstance(item, (int, float)) for item in data)
            return num_list
        if isinstance(data, (int, float)):
            return True
        return False

    def ingest(self, data: Any) -> None:
        if not self.validate(data):
            raise ValueError("Got exception: Improper numeric data")
        if isinstance(data, list):
            for item in data:
                self.data.append(str(item))
        else:
            self.data.append(str(data))




class TextProcessor(DataProcessor):
    def __init__(self) -> None:
        super().__init__()

    def validate(self, data: Any) -> bool:
        if isinstance(data, list):
            num_list: bool = all(isinstance(item, (str)) for item in data)
            return num_list
        if isinstance(data, str):
            return True
        return False

    def ingest(self, data: Any) -> None:
        if not self.validate(data):
            raise ValueError("Got exception: Improper numeric data")
        if isinstance(data, (list)):
            for item in data:
                self.data.append(str(item))
        else:
            self.data.append(str(data))


class LogProcessor(DataProcessor):
    def __init__(self) -> None:
        super().__init__()

    def validate(self, data: Any) -> bool:
        if not data:
            return False
        if isinstance(data, list):
            is_list: bool = all(
                isinstance(element, dict)
                and all(
                    isinstance(key, str) and isinstance(value, str)
                    for key, value in element.items()
                )
                for element in data)
            return is_list
        if isinstance(data, dict):
            is_dict: bool = all(isinstance(key, str) and isinstance(value, str) for key, value in data.items())
            return is_dict
        return False

    def ingest(self, data: Any) -> None:
        if not self.validate(data):
            raise ValueError(f"Got exception: Improper data")
        self.data.append(str(data))


if __name__ == "__main__":
    number_ob = NumericProcessor()
    text_ob = TextProcessor()
    log = LogProcessor()
    _dict = {'name': 'Jake', "22": "22"}
    _list = [1, 2, 3, 4, 5]
    test_n: int = 42
    test_text: str = "Hello"
    print("=== Code Nexus - Data Processor ===\n")
    print("Testing Numeric Processor...")
    print(f"Trying to validate input '{test_n}':", number_ob.validate(test_n))
    print(f"Trying to validate input '{test_text}':", number_ob.validate(test_text))
    number_ob.validate(test_text)
    try:
        number_ob.ingest(test_text)
        print(number_ob.output())
    except ValueError as error:
        print(error)
    number_ob.validate(_list)
    number_ob.ingest(_list)
    number_ob.output()
    for item in _list:
        
        number_ob.validate(item)
        number_ob.ingest(item)
        print(f"{number_ob.output()}")
    print(number_ob.data)
    text_ob.ingest("42")
    print(text_ob.data)
    print(text_ob.output())
    log.ingest(_dict)
    print(log.data)
    print(log.output())



