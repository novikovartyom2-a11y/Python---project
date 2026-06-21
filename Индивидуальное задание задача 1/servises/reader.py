def read_from_file(filename):
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            lines = [line.strip() for line in f if line.strip()]

        if not lines:
            return None, 'Файл пуст'

        n = int(lines[0])
        stacks = []

        for i in range(1, n + 1):
            if i >= len(lines):
                return None, f'Нет данных для стопки {i}'

            parts = list(map(int, lines[i].split()))
            if not parts:
                stacks.append([])
                continue

            ki = parts[0]
            data = parts[1:1 + ki]

            if len(data) != ki:
                return None, f'Ошибка формата в стопке {i}'

            stacks.append(data)

        return (n, stacks), None

    except ValueError:
        return None, 'Ошибка: некорректные числа в файле'
    except Exception as e:
        return None, f'Неизвестная ошибка: {str(e)}'