from tree import OakTree


def parse_tree_from_lines(lines: list[str]) -> OakTree:
    """
    Разбирает список строк входного формата задачи и строит граф дерева
    Формат: первая строка — M (число гнёзд), далее M строк: ni li [соседи]
    """
    oak = OakTree()
    it = iter(lines)

    m_line = next(it).strip()
    m = int(m_line)
    oak.size = m

    raw: dict[int, tuple[int, list[int]]] = {}

    for node_id in range(1, m + 1):
        parts = next(it).split()
        n_i = int(parts[0])   # количество соседей
        l_i = int(parts[1])   # количество писем
        neighbors = [int(parts[2 + k]) for k in range(n_i)]
        raw[node_id] = (l_i, neighbors)
        oak.add_node(node_id, l_i)

    # Рёбра добавляем по направлению от меньшего к большему - не дублировать
    added = set()
    for node_id, (_, neighbors) in raw.items():
        for nb in neighbors:
            edge = (min(node_id, nb), max(node_id, nb))
            if edge not in added:
                oak.add_edge(node_id, nb)
                added.add(edge)

    return oak


def read_tree_from_file(path: str) -> OakTree: # Все
    try:
        with open(path, encoding='utf-8') as f:
            lines = [l for l in f if l.strip()]
    except FileNotFoundError:
        raise FileNotFoundError(f"Файл '{path}' не найден.")
    except OSError as e:
        raise OSError(f"Ошибка чтения файла '{path}': {e}")

    return parse_tree_from_lines(lines)


def read_tree_from_stdin() -> OakTree: # С клавиатуры
    print("Введите количество гнёзд M:")
    lines = []
    m_line = input().strip()
    try:
        m = int(m_line)
        if m <= 0 or m >= 1000:
            raise ValueError
    except ValueError:
        raise ValueError("M должно быть целым числом от 1 до 999")

    lines.append(m_line)
    print(f"Введите {m} строк (ni li - кол-во соседей и кол-во писем):")
    for _ in range(m):
        lines.append(input())

    return parse_tree_from_lines(lines)