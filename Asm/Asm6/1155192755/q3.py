class SensitiveData:
    def __init__(self, content: str):
        self._sensitive_content = content

    def get_content(self) -> str:
        return self._sensitive_content

    def set_content(self, content: str) -> None:
        self._sensitive_content = content


class SensitiveAdapter:
    """Adapt SensitiveData to Data-like interface"""
    def __init__(self, sensitive: SensitiveData):
        self._sensitive = sensitive

    def get_content(self):
        return self._sensitive.get_content()

    def set_content(self, c):
        self._sensitive.set_content(c)


# Example reusable filter
class UpperCaseFilter:
    def process_data(self, data):
        data.set_content(data.get_content().upper())


def example():
    s = SensitiveData("hello")
    wrapped = SensitiveAdapter(s)

    UpperCaseFilter().process_data(wrapped)

    print("After:", s.get_content())  # "HELLO"


if __name__ == "__main__":
    example()
