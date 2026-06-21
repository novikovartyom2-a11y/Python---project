from models.stack import Stack

class ContainerSolver:
    def __init__(self, n, stacks_data):
        self.n = n
        self.stacks = []
        self.moves = []

        for i in range(n):
            s = Stack()

            if i < len(stacks_data):
                for item in stacks_data[i]:
                    s.push(item)

            self.stacks.append(s)

    def target_stack(self, item_type):
        if not isinstance(item_type, int):
            return -1
        return item_type - 1

    def is_correct(self):
        for i in range(self.n):
            items = self.stacks[i].get_all()

            for item in items:
                if not isinstance(item, int):
                    return False
                if item != i + 1:
                    return False
        return True

    def get_top(self, idx):
        if idx < 0 or idx >= self.n:
            return None
        if self.stacks[idx].is_empty():
            return None
        return self.stacks[idx].peek()

    def safe_pop(self, idx):
        if idx < 0 or idx >= self.n:
            return None
        if self.stacks[idx].is_empty():
            return None
        return self.stacks[idx].pop()

    def safe_push(self, idx, value):
        if idx < 0 or idx >= self.n:
            return
        self.stacks[idx].push(value)

    def solve(self):
        # Алгоритм:
        # 1. Пока не достигнуто корректное состояние:
        # 2. Пытаемся переместить контейнер в целевую стопку
        # 3. Если невозможно — используем буферную стопку
        # 4. Повторяем до решения или лимита итераций
        if self.is_correct():
            return []

        max_iter = 100000
        for _ in range(max_iter):
            if self.is_correct():
                return self.moves

            moved = False

            for from_idx in range(self.n):
                top = self.get_top(from_idx)
                if top is None:
                    continue

                target = self.target_stack(top)

                if target < 0 or target >= self.n:
                    continue

                if from_idx == target:
                    continue

                target_top = self.get_top(target)

                if target_top is None or self.target_stack(target_top) == target:
                    container = self.safe_pop(from_idx)
                    if container is None:
                        continue

                    self.safe_push(target, container)
                    self.moves.append((from_idx + 1, target + 1))
                    moved = True
                    break

            if moved:
                continue

            empty = [i for i in range(self.n) if self.stacks[i].is_empty()]

            if empty:
                buffer = empty[0]

                for from_idx in range(self.n):
                    top = self.get_top(from_idx)
                    if top is None:
                        continue

                    target = self.target_stack(top)

                    if from_idx != target:
                        container = self.safe_pop(from_idx)
                        if container is None:
                            continue

                        self.safe_push(buffer, container)
                        self.moves.append((from_idx + 1, buffer + 1))
                        moved = True
                        break

            if not moved:
                return 0

        return 0 if not self.is_correct() else self.moves