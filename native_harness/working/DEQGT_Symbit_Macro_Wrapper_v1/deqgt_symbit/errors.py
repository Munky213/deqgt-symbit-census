"""Named refusal contract: no implied zero or placeholder numerical output."""
class Refusal(Exception):
    def __init__(self, code: str, detail: str):
        self.code = code
        self.detail = detail
        super().__init__(f'{code}: {detail}')
