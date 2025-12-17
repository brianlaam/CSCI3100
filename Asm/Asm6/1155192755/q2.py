from typing import List
from abc import ABC, abstractmethod
from datetime import datetime
from typing import Dict

class DataMetadataType:
    DATA_METADATA_CREATION_TIME ="creation_time"
    DATA_METADATA_MODIFIED_TIME ="modified_time"

class Data:
    def __init__(self, content: str, metadata: Dict[str, str]):
        self._content = content
        self._metadata = metadata
        self._metadata[DataMetadataType.DATA_METADATA_CREATION_TIME] = str(datetime.now())

    def get_content(self) -> str:
        return self._content

    def set_content(self, content: str) -> None:
        self._content = content
        self._metadata[DataMetadataType.DATA_METADATA_MODIFIED_TIME] = str(datetime.now())


# ========== Filter Interface ==========
class Filter(ABC):
    @abstractmethod
    def process_data(self, data: Data) -> None:
        pass


# ========== Mock Filters ==========
class MockUpperCase(Filter):
    def process_data(self, data: Data):
        pass    # no implementation


class MockRemoveLastCharacter(Filter):
    def process_data(self, data: Data):
        pass    # no implementation


# ========== Abstract Config ==========
class Config(ABC):
    @abstractmethod
    def parse_and_create_filter_chain(self, config_file: str) -> List[Filter]:
        pass


# ========== Mock Config ==========
class MockConfig(Config):
    def parse_and_create_filter_chain(self, config_file: str) -> List[Filter]:
        f1 = MockUpperCase()
        f2 = MockRemoveLastCharacter()
        return [f1, f2, f2]


# ========== Pipeline ==========
class Pipeline:
    def __init__(self, filters: List[Filter]):
        self._filters = filters

    def run(self, data: Data) -> None:
        for f in self._filters:
            f.process_data(data)


# ========== Main Setup ==========
def main():
    config = MockConfig()
    filters = config.parse_and_create_filter_chain("mock.cfg")

    pipeline = Pipeline(filters)
    d = Data("hello", {})
    pipeline.run(d)

    print("Mock pipeline executed.")


if __name__ == "__main__":
    main()
