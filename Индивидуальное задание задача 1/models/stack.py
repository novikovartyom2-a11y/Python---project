class Node:

    def __init__(self, value):
        self.value = value
        self.next = None


class Stack:

    def __init__(self):
        self._top = None
        self._size = 0

    def push(self, item):
        new_node = Node(item)
        new_node.next = self._top
        self._top = new_node
        self._size += 1

    def pop(self):
        if self.is_empty():
            return None
        value = self._top.value
        self._top = self._top.next
        self._size -= 1
        return value

    def peek(self):
        if self.is_empty():
            return None
        return self._top.value

    def is_empty(self):
        return self._top is None

    def size(self):
        return self._size

    def get_all(self):
        result = []
        current = self._top
        temp = []
        while current:
            temp.append(current.value)
            current = current.next
        return list(reversed(temp))