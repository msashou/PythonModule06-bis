from abc import ABC, abstractmethod
from typing import Any


class DataProcessor(ABC):
    def __init__(self) -> None:
        self._storage: list[tuple[int, str]] = []
        self._rank: int = 0

    @abstractmethod
    def validate(self, data: Any) -> bool:
        ...

    @abstractmethod
    def ingest(self, data: Any) -> None:
        ...

    def _store(self, value: str) -> None:
        self._storage.append((self._rank, value))
        self._rank += 1

    def output(self) -> tuple[int, str]:
        return self._storage.pop(0)


class NumericProcessor(DataProcessor):
    def _is_number(self, x: Any) -> bool:
        return isinstance(x, (int, float)) and not isinstance(x, bool)

    def validate(self, data: Any) -> bool:
        if self._is_number(data) is True:
            return True
        elif isinstance(data, list) and all(self._is_number(x) for x in data):
            return True
        return False

    def ingest(self, data: int | float | list[int | float]) -> None:
        if self.validate(data) is False:
            raise ValueError("Improper numeric data")
        elif isinstance(data, list):
            for char in data:
                self._store(str(char))
        else:
            self._store(str(data))


class TextProcessor(DataProcessor):
    def validate(self, data: Any) -> bool:
        if isinstance(data, str) is True:
            return True
        elif isinstance(data, list) and all(
                isinstance(char, str) for char in data
                    ):
            return True
        return False

    def ingest(self, data: str | list[str]) -> None:
        if self.validate(data) is False:
            raise ValueError("Improper text data")
        elif isinstance(data, list):
            for x in data:
                self._store(x)
        else:
            self._store(data)


class LogProcessor(DataProcessor):
    def _is_log(self, x: Any) -> bool:
        if isinstance(x, dict) is False:
            return False
        elif all(isinstance(k, str)
                 and isinstance(v, str) for k, v in x.items()) is False:
            return False
        elif "log_level" not in x or "log_message" not in x:
            return False
        else:
            return True

    def validate(self, data: Any) -> bool:
        if self._is_log(data):
            return True
        elif isinstance(data, list) and all(self._is_log(x) for x in data):
            return True
        else:
            return False

    def ingest(self, data: dict[str, str] | list[dict[str, str]]) -> None:
        if self.validate(data) is False:
            raise ValueError("Improper log data")
        elif isinstance(data, dict):
            self._store(f"{data['log_level']}: {data['log_message']}")
        else:
            for d in data:
                self._store(f"{d['log_level']}: {d['log_message']}")


if __name__ == "__main__":
    print("=== Code Nexus - Data Processor ===")
    print("")
    print("Testing Numeric Processor...")
    n = NumericProcessor()
    print(f"Trying to validate input '42': {n.validate(42)}")
    print(f"Trying to validate input 'Hello': {n.validate('Hello')}")
    print("Test invalid ingestion of string 'foo' without prior validation:")
    try:
        n.ingest('foo')
    except ValueError as e:
        print(f"Got exception: {e}")
    num_data: list[int | float] = [1, 2, 3, 4, 5]
    print(f"Processing data: {num_data}")
    n.ingest(num_data)
    print("Extracting 3 values...")
    for nbr in range(3):
        rank, value = n.output()
        print(f"Numeric value {nbr}: {value}")
    print("")

    print("Testing Text Processor...")
    t = TextProcessor()
    print(f"Trying to validate input '42': {t.validate(42)}")
    data = ['Hello', 'Nexus', 'World']
    print(f"Processing data: {data}")
    t.ingest(data)
    print("Extracting 1 value...")
    rank, value = t.output()
    print(f"Text value 0: {value}")
    print("")

    print("Testing Log Processor...")
    log = LogProcessor()
    print(f"Trying to validate input 'Hello': {log.validate('Hello')}")
    log_data = [{'log_level': 'NOTICE', 'log_message': 'Connection to server'},
                {'log_level': 'ERROR', 'log_message': 'Unauthorized access!!'}]
    print(f"Processing data: {log_data}")
    log.ingest(log_data)
    print("Extracting 2 values...")
    for s in range(2):
        rank, value = log.output()
        print(f"Log entry {s}: {value}")
    log.ingest({'log_level': 'INFO', 'log_message': 'test'})
