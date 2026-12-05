from abc import ABC, abstractmethod
from typing import Any


class DataProcessor(ABC):
    def __init__(self) -> None:
        self._storage: list[tuple[int, str]] = []
        self._rank: int = 0

    def validate(self, data: Any) -> bool:
        ...

    def ingest(self, data: Any) -> None:
        ...

    def _store(self, value: str) -> None:
        self._storage.append((self._rank, value))
        self._rank += 1

    def output(self) -> tuple[int, str]:
        return self._storage.pop(0)


class DataStream:
    def __init__(self) -> None:

    def register_processor(self, proc: DataProcessor) -> None:

    def print_processors_starts(self) -> None:

    

if __name__ == "__main__":
    print("=== Code Nexus - Data Stream ===")
    print("")
    print("")
