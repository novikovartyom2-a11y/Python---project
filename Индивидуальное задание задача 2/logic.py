from tree import OakTree


def _find_path(oak: OakTree, start: int, end: int) -> list[int]:
    """
    Поиск пути от start до end в дереве через BFS
    В дереве путь единственен и возвращает список вершин
    """
    if start == end:
        return [start]

    visited_bfs = {start}
    queue: list[tuple[int, list[int]]] = [(start, [start])]
    head = 0

    while head < len(queue):
        current, path = queue[head]
        head += 1
        for nb in oak.get_node(current).neighbors:
            if nb not in visited_bfs:
                new_path = path + [nb]
                if nb == end:
                    return new_path
                visited_bfs.add(nb)
                queue.append((nb, new_path))

    return []


def _apologies_on_segment(path: list[int], delivered: set[int],
                           all_recipients: set[int]) -> int:
    """
    Считает извинения при движении по сегменту пути

    Тритон извиняется перед каждым промежуточным гнездом (не первым и не последним),
    которое не получает письмо именно в этой доставке. Это происходит если гнездо:
      - не является адресатом вообще - нет писем
      - уже получило почту на предыдущем шаге - вход в delivered
    Конечный узел (path[-1]) всегда является адресатом текущей доставки - без извинений
    """
    count = 0
    for node_id in path[1:-1]:  # промежуточные узлы
        if node_id not in all_recipients or node_id in delivered:
            count += 1
    return count


def _route_apologies(oak: OakTree, route: list[int],
                     all_recipients: set[int]) -> int:
    """
    Симулирует полный маршрут тритона по списку адресатов и суммирует извинения.
    """
    delivered: set[int] = set()
    if route[0] in all_recipients:
        delivered.add(route[0])

    total = 0
    for i in range(len(route) - 1):
        path = _find_path(oak, route[i], route[i + 1])
        total += _apologies_on_segment(path, delivered, all_recipients)
        for node_id in path:
            if node_id in all_recipients:
                delivered.add(node_id)

    return total


def _permutations(lst: list) -> list[list]:
    """Все перестановки списка тк нет итертулс"""
    if len(lst) <= 1:
        return [lst[:]]
    result = []
    for i in range(len(lst)):
        rest = lst[:i] + lst[i + 1:]
        for perm in _permutations(rest):
            result.append([lst[i]] + perm)
    return result


def compute_min_apologies(oak: OakTree) -> int:
    """
    Вычисляет минимальное число извинений при доставке всей корреспонденции.

    Алгоритм:
      1. Определяется список адресатов — гнёзд, у которых letters > 0
      2. Тритон стартует из узла 1.
      3. Для M <= 8 адресатов: перебираются все перестановки порядка обхода,
         выбирается порядок с минимумом извинений
      4. Для M > 8: применяется жадная стратегия — на каждом шаге выбирается
         следующий адресат с наименьшим числом извинений на текущем сегменте
    """
    recipients_set = set(oak.get_recipients())
    if not recipients_set:
        return 0

    start = 1
    remaining = [r for r in recipients_set if r != start]

    if len(remaining) <= 8:
        best = float('inf')
        for perm in _permutations(remaining):
            route = [start] + perm
            ap = _route_apologies(oak, route, recipients_set)
            if ap < best:
                best = ap
        return int(best)
    else:
        # Жадный алгоритм
        delivered: set[int] = set()
        if start in recipients_set:
            delivered.add(start)

        current = start
        total = 0
        left = list(remaining)

        while left:
            best_target = left[0]
            best_path = _find_path(oak, current, best_target)
            best_ap = _apologies_on_segment(best_path, delivered, recipients_set)

            for target in left[1:]:
                path = _find_path(oak, current, target)
                ap = _apologies_on_segment(path, delivered, recipients_set)
                if ap < best_ap:
                    best_ap = ap
                    best_path = path
                    best_target = target

            total += best_ap
            for node_id in best_path:
                if node_id in recipients_set:
                    delivered.add(node_id)
            current = best_target
            left.remove(best_target)

        return total