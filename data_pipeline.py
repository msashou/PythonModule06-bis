from abc import ABC, abstractmethod
from typing import Any, Protocol


class DataProcessor(ABC):
    def __init__(self) -> None:
        self._storage: list[tuple[int, str]] = []
        self._rank: int = 0
        self.procname = ""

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

    def getrank(self) -> int:
        return self._rank

    def storage_len(self) -> int:
        return len(self._storage)


class NumericProcessor(DataProcessor):
    def __init__(self) -> None:
        super().__init__()
        self.procname = "Numeric Processor"

    def _is_number(self, x: Any) -> bool:
        return isinstance(x, (int, float)) and not isinstance(x, bool)

    def validate(self, data: Any) -> bool:
        if self._is_number(data) is True:
            return True
        elif isinstance(data, list) and all(self._is_number(x) for x in data):
            return True
        return False

    def ingest(self, data: int | float | list[int | float]) -> None:
        if not self.validate(data):
            raise ValueError("Improper numeric data")
        elif isinstance(data, list):
            for char in data:
                self._store(str(char))
        else:
            self._store(str(data))


class TextProcessor(DataProcessor):
    def __init__(self) -> None:
        super().__init__()
        self.procname = "Text Processor"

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
    def __init__(self) -> None:
        super().__init__()
        self.procname = "Log Processor"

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


class ExportPlugin(Protocol):
    def process_output(self, data: list[tuple[int, str]]) -> None:
        ...


class CsvExportPlugin():
    def process_output(self, data: list[tuple[int, str]]) -> None:
        csv_line = ",".join(x[1] for x in data)
        print("CSV Output:")
        print(f"{csv_line}")


class JsonExportPlugin():
    def process_output(self, data: list[tuple[int, str]]) -> None:
        items: list[str] = []
        for num, text in data:
            items.append(f'"item_{num}": "{text}"')
        joined_items = ", ".join(items)
        print("JSON Output:")
        print(f"{{{joined_items}}}")


class DataStream:
    def __init__(self) -> None:
        self._processors: list[DataProcessor] = []

    def register_processor(self, proc: DataProcessor) -> None:
        self._processors.append(proc)

    def process_stream(self, stream: list[Any]) -> None:
        for element in stream:
            for proc in self._processors:
                if proc.validate(element) is True:
                    try:
                        proc.ingest(element)
                    except ValueError as err:
                        print(err)
                    else:
                        break
            else:
                print("DataStream error - Can't process element in stream:"
                      f" {element}")

    def print_processors_stats(self) -> None:
        if self._processors:
            for proc in self._processors:
                print(f"{proc.procname}: total {proc.getrank()} "
                      f"items processed, remaining {proc.storage_len()} "
                      "on processor")
        else:
            print("No processor found, no data")

    def output_pipeline(self, nb: int, plugin: ExportPlugin) -> None:
        for proc in self._processors:
            tmp_list: list[tuple[int, str]] = []
            for _ in range(min(nb, proc.storage_len())):
                tmp_list.append(proc.output())
            plugin.process_output(tmp_list)


if __name__ == "__main__":
    print("=== Code Nexus - Data Pipeline ===\n")
    print("Initialize Data Stream...\n")
    stream = DataStream()
    print("== DataStream statistics ==")
    stream.print_processors_stats()
    print("")
    num = NumericProcessor()
    tex = TextProcessor()
    log = LogProcessor()
    print("Registering Processors\n")
    stream.register_processor(num)
    stream.register_processor(tex)
    stream.register_processor(log)
    batch = ['Hello world', [3.14, -1, 2.71],
             [{'log_level': 'WARNING', 'log_message': 'Telnet access! '
              'Use ssh instead'},
             {'log_level': 'INFO', 'log_message': 'User wil is connected'}],
             42, ['Hi', 'five']]
    print(f"Send first batch of data on stream: {batch}\n")
    stream.process_stream(batch)
    print("== DataStream statistics ==")
    stream.print_processors_stats()
    print("")
    print("Send 3 processed data from each processor to a CSV plugin:")
    csv = CsvExportPlugin()
    stream.output_pipeline(3, csv)
    print("== DataStream statistics ==")
    stream.print_processors_stats()
    new_batch = [21, ['I love AI', 'LLMs are wonderful', 'Stay healthy'], [
                 {'log_level': 'ERROR', 'log_message': '500 server crash'},
                 {'log_level': 'NOTICE', 'log_message': 'Certificate expires '
                  'in 10 days'}], [32, 42, 64, 84, 128, 168], 'World hello']
    print(f"Send another batch of data: {new_batch}")
    stream.process_stream(new_batch)
    print("== DataStream statistics ==")
    stream.print_processors_stats()
    print("Send 5 processed data from each processor to a JSON plugin:")
    json = JsonExportPlugin()
    stream.output_pipeline(5, json)
    print("== DataStream statistics ==")
    stream.print_processors_stats()
