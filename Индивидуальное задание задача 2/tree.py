class TreeNode:

    def __init__(self, node_id: int, letters: int):
        self.node_id = node_id      # уникальный номер гнезда
        self.letters = letters      # количество писем для этого гнезда
        self.neighbors: list[int] = []  # список соседних гнёзд

    def add_neighbor(self, neighbor_id: int) -> None:
        self.neighbors.append(neighbor_id)


class OakTree: #Граф как дуб: узлы - гнёзда, рёбра - ветки между ними.

    def __init__(self):
        self.nodes: dict[int, TreeNode] = {}
        self.size: int = 0

    def add_node(self, node_id: int, letters: int) -> None:
        self.nodes[node_id] = TreeNode(node_id, letters)

    def add_edge(self, u: int, v: int) -> None:
        self.nodes[u].add_neighbor(v)
        self.nodes[v].add_neighbor(u)

    def get_node(self, node_id: int) -> TreeNode:
        return self.nodes[node_id]

    def get_recipients(self) -> list[int]: # Возвращает список id гнёзд - куда нужно доставить хотя бы одно письмо
        return [nid for nid, node in self.nodes.items() if node.letters > 0]