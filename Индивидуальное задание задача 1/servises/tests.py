from logic.solver import ContainerSolver
from servises.reader import read_from_file


def run_solver(n, stacks):
    solver = ContainerSolver(n, stacks)
    result = solver.solve()

    if result == 0:
        print('Результат:')
        print('Решения нет')
    elif result == []:
        print('Результат:')
        print('Контейнеры уже правильно распределены')
    else:
        print('Результат:')
        for move in result:
            print(f'{move[0]} {move[1]}')

tests_info = {
    1: "Базовый тест (перемешанные контейнеры)",
    2: "Уже отсортировано",
    3: "Нет решения",
    4: "Граничный случай (N=1)",
    5: "Сложный случай",
    6: "Большой объем данных",
    7: "Ошибка: некорректные числа",
    8: "Ошибка: неверный формат"
}
def run_all_tests():

    for i in range(1, 8+1):
        file = f'tests/test{i}.txt'

        print(f"\n{tests_info.get(i, 'Тест')}")
        print(f"Тест: test{i}.txt")

        data, error = read_from_file(file)

        if error:
            print(f'Ошибка: {error}')
            print('Ошибка в файле')
            continue

        n, stacks = data
        print(f'  N = {n}')

        for idx, st in enumerate(stacks):
            print(f'Стопка {idx + 1}: {', '.join(map(str, st)) if st else 'пуста'}')

        run_solver(n, stacks)

    print()