from servises.reader import read_from_file
from servises.tests import run_solver, run_all_tests

class Menu:
    def run(self):
        while True:
            print('1 - Ввод с клавиатуры')
            print('2 - Загрузка из файла')
            print('3 - Запуск всех тестов')
            print('4 - Выход')

            choice = input('Выберите пункт: ')

            if choice == '1':
                self.manual_input()

            elif choice == '2':
                self.file()

            elif choice == '3':
                run_all_tests()

            elif choice == '4':
                print('Выход')
                break

            else:
                print('Неверный пункт меню')

    def manual_input(self):
        try:
            n = int(input('Введите N: '))
            stacks = []

            for i in range(n):
                parts = list(map(int, input(f'Стопка {i+1}: ').split()))
                ki = parts[0]
                stacks.append(parts[1:1 + ki])

            run_solver(n, stacks)

        except ValueError:
            print('Ввод должен быть числом')

    def file(self):
        name = input('Введите имя файла (например test1.txt): ').strip()

        if not name.startswith('tests/'):
            name = 'tests/' + name

        if not name.endswith('.txt'):
            name += '.txt'

        data, error = read_from_file(name)

        if error:
            print(f'Ошибка: {error}')
            return

        n, stacks = data
        run_solver(n, stacks)