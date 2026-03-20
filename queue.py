class Queue:
    def __init__(self, size=9):
        self.size = size
        self.arr = []  # Use a list, grow up to size
        self.farr = []

    def enqueue(self, value: str, formatted : str):
        if not value:  # Don't store empty clipboard
            return
        if len(self.arr) >= self.size:
            self.arr.pop(0)  # Remove oldest
            self.farr.pop(0)
        self.arr.append(value)
        self.farr.append(formatted)

    def get_last(self):
        return self.arr[-1] if self.arr else None

    def get_item_at(self, index: int):
        if index >= len(self.arr) or not self.arr:
            return
        return self.arr[index]