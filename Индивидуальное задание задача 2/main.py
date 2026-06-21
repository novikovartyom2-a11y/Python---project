from io_handler import read_tree_from_file, parse_tree_from_lines
from logic import compute_min_apologies

TESTS_DIR = "tests"
TEST_FILES = [
    "tests/test1.txt", # Пример из задания (M=5)
    "tests/test2.txt", # Одно гнездо, есть письмо
    "tests/test3.txt", # Одно гнездо, писем нет
    "tests/test4.txt", # Цепочка из 4, письма в крайних
    "tests/test5.txt", # Звезда: центр без писем, 3 листа с письмами
    "tests/test6.txt", # Дерево без адресатов
    "tests/test7.txt", # Дерево с двумя ветками, письма в листьях разных веток
]

def _print_menu() -> None:
    print(" Почтальён — минимизатор извинений тритона")
    print("  1 - Ввести данные вручную")
    print("  2 - Загрузить данные из файла")
    print("  3 - Запустить все тесты")
    print("  0 - Выход")


def _print_file_contents(lines: list[str]) -> None:
    for line in lines:
        print(f"    {line.rstrip()}")


def _describe_tree(oak) -> None:
    print(f"  M = {oak.size} (гнёзд на дубе)")
    recipients = oak.get_recipients()
    if recipients:
        rec_str = ", ".join(
            f"гнездо {nid} ({oak.get_node(nid).letters} писем)"
            for nid in sorted(recipients)
        )
        print(f"  Адресаты: {rec_str}")
    else:
        print("  Адресатов нет (все письма = 0)")


def _load_file(path: str) -> list[str]:
    with open(path, encoding="utf-8") as f:
        return [line for line in f if line.strip()]


def _run_manual() -> None:
    from io_handler import read_tree_from_stdin
    try:
        oak = read_tree_from_stdin()
        result = compute_min_apologies(oak)
        print()
        _describe_tree(oak)
        print(f"  Результат: {result} извинений")
    except (ValueError, KeyError, IndexError) as e:
        print(f"\n Нет данных {e}")


def _run_file() -> None:
    filename = input("\nВведите имя файла (например - test1.txt): ").strip()
    if not filename:
        print("Имя файла не может быть пустым.")
        return

    if not filename.endswith(".txt"):
        filename += ".txt"

    path = TESTS_DIR + "/" + filename
    if path not in TEST_FILES:
        print(f"\nФайл '{filename}' не найден в папке tests/")
        return

    try:
        raw_lines = _load_file(path)
        print(f"\n Файл: {filename}")
        print("Содержимое:")
        _print_file_contents(raw_lines)
        oak = parse_tree_from_lines(raw_lines)
        _describe_tree(oak)
        result = compute_min_apologies(oak)
        print(f"Результат: {result} извинений")
    except (ValueError, KeyError, IndexError) as e:
        print(f"\nНет данных {e}")


def _run_tests() -> None:
    print("Запуск всех тестов")
    print( )

    for path in TEST_FILES:
        filename = path.split("/")[-1]
        print(f"\n {filename}")
        try:
            raw_lines = _load_file(path)
            print(" Содержимое файла:")
            _print_file_contents(raw_lines)
            oak = parse_tree_from_lines(raw_lines)
            _describe_tree(oak)
            result = compute_min_apologies(oak)
            print(f"  Результат: {result} извинений")
            print( )
        except FileNotFoundError:
            print(f" Файл не найден")
        except (ValueError, KeyError, IndexError) as e:
            print(f" Нет данных - {e}")


def main() -> None:
    actions = {
        "1": _run_manual,
        "2": _run_file,
        "3": _run_tests,
    }

    while True:
        _print_menu()
        choice = input("Выберите пункт меню: ").strip()

        if choice == "0":
            print("Программа закрыта")
            break
        elif choice in actions:
            actions[choice]()
        else:
            print("Неверный пункт меню - Введите число от 0 до 3")


if __name__ == "__main__":
    main()