#!/usr/bin/env python3


#!/usr/bin/env python3
from abc import ABC, abstractmethod
from typing import Any
import typing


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
            current_rank: int = self.rank
            self.rank += 1
            return current_rank, item
        except IndexError:
            raise IndexError("Index error")


class NumericProcessor(DataProcessor):
    def __init__(self) -> None:
        super().__init__()

    def validate(self, data: Any) -> bool:
        if isinstance(data, list) and not data:
            return True
        if isinstance(data, list):
            num_list: bool = all(
                isinstance(item, (int, float)) for item in data)
            return num_list
        if isinstance(data, (int, float)):
            return True
        return False

    def ingest(self, data: Any) -> None:
        if not self.validate(data):
            raise ValueError(" Got exception: Improper numeric data")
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
            raise ValueError(" Got exception: Improper text data")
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
            is_dict: bool = all(
                isinstance(key, str) and isinstance(value, str)
                for key, value in data.items())
            return is_dict
        return False

    def ingest(self, data: Any) -> None:
        if not self.validate(data):
            raise ValueError(" Got exception: Improper Log data")
        if isinstance(data, (list)):
            for item in data:
                entry = f"{item['log_level']}: {item['log_message']}"
                self.data.append(str(entry))
        else:
            entry = f"{data['log_level']}: {data['log_message']}"
            self.data.append(entry)


class DataStream:
    def __init__(self) -> None:
        self.processor: list[DataProcessor] = []

    def register_processor(self, proc: DataProcessor) -> None:
        self.processor.append(proc)

    def process_stream(self, stream: list[typing.Any]) -> None:
        self.stream = stream
        for element in self.stream:
            for instance in self.processor:
                if instance.validate(element):
                    instance.ingest(element)
                    break
                else:
                    raise ValueError("No rocessor found, no data")
            if isinstance(element, (str, list)):
                element.register_processor(NumericProcessor())

    def print_processors_stats(self) -> None:
        print(self.processor)

if __name__ == "__main__":
    mix_data = []
    def mixed_data_generator():
        yield "  hello world  "
        yield 42
        yield {"user_id": 101, "status": "active"}
        yield 3.14159  # Will trigger the fallback handler
    for item in mixed_data_generator():
        mix_data.append(item)
    proc = DataStream.register_processor(DataProcessor)
    stream_data = DataProcessor()
    stream_data.DataStream.process_stream(mix_data)
    print(DataProcessor.output())

    
    # number_ob = NumericProcessor()
    # text_ob = TextProcessor()
    # log_ob = LogProcessor()
    # _dict = [{
    #     'log_level': 'NOTICE', 'log_message': 'Connection to server'},
    #     {
    #     'log_level': 'ERROR', 'log_message': 'Unauthorized access!!'
    #     }]
    # _list_num = [1, 2, 3, 4, 5]
    # _list_text = ["Hello", "Nexus", "World"]
    # foo = "foo"
    # test_n: int = 42
    # test_text: str = "Hello"
    # print("=== Code Nexus - Data Processor ===\n")
    # print("Testing Numeric Processor...")
    # print(f" Trying to validate input '{test_n}':",
    #       number_ob.validate(test_n))
    # print(f" Trying to validate input '{test_text}':",
    #       number_ob.validate(test_text))
    # print(f" Test invalid ingestion of string '{foo}'"
    #       f"without prior validation")
    # try:
    #     number_ob.ingest('foo')
    #     print(number_ob.output())
    # except ValueError as error:
    #     print(error)
    # print(" Processing data:", _list_num)
    # print(" Extracting 3 values...")
    # for content in _list_num[:3]:
    #     number_ob.validate(content)
    #     number_ob.ingest(content)
    #     rank, item = number_ob.output()
    #     print(f" Numeric value {rank}: {item}")
    # print("\nTesting Text Processor...")
    # print(f" Trying to validate input '{test_n}':", text_ob.validate(test_n))
    # print(" Processing data:", _list_text)
    # print(" Extracting 1 value...")
    # for content in _list_text[:1]:
    #     text_ob.validate(content)
    #     text_ob.ingest(content)
    #     rank, item = text_ob.output()
    #     print(f" Text value {rank}: {item}")
    # print("\nTestix Log Processor...")
    # print(f" Trying to validate input '{test_text}':",
    #       log_ob.validate(test_text))
    # print(f"Processing data: {_dict}")
    # for content in _dict:
    #     log_ob.validate(content)
    #     log_ob.ingest(content)
    #     rank, item = log_ob.output()
    #     print(f" Log entry {rank}: {item}")


    # process = DataStream()
    # print(process.process_stream(list["Hello"]))
    # print(process.print_processors_stats())
