
from abc import ABC, abstractmethod
from typing import Any

class DataProcessor(ABC):

    @abstractmethod
    def validate(self, data: Any) -> bool:
        pass

class TestProcessor(DataProcessor):

    def validate(self, data: Any) -> Any:
        return isinstance(data, (str, list))


if __name__ == "__main__":
    processor = TestProcessor()
    print(processor.validate(42))
    print(processor.validate("hello"))
    print(processor.validate([1, 2, 3]))
    print(processor.validate({"name": "Bruno"}))
