class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


def insert(root, data, level=0, is_duplicate=False):
    # Добавление элемента в дерево. без дубликатов
    if root is None:
        if is_duplicate and level > 6:
            print(f"Вы првевысили шестой уровень. Хватит уже добавлять {data}!")
            return None
        return Node(data)


    if data < root.data: # Все таки попросили не исключать дубликаты
        root.left = insert(root.left, data, level + 1, is_duplicate)
    elif data > root.data:
        root.right = insert(root.right, data, level + 1, is_duplicate)
    else:
        root.left = insert(root.left, data, level + 1, True)
    return root


def print_tree(root, level=0):
    if root is not None:
        print_tree(root.right, level + 1)
        print("   " * level + str(root.data))   
        print_tree(root.left, level + 1)


def search(root, value):
    if root is None:
        return False
    if root.data == value:
        return True
    elif value < root.data:
        return search(root.left, value)
    else:
        return search(root.right, value)


def count_occurrences(root, value):
    # Подсчёт числа вхождений value
    if root is None:
        return 0
    count = 1 if root.data == value else 0
    return count + count_occurrences(root.left, value) + count_occurrences(root.right, value)


def find_levels(root, value, level=0, res=None):
    if res is None:
        res = []
    if root is None:
        return res
    if root.data == value:
        res.append(level)

    find_levels(root.left, value, level + 1, res)
    find_levels(root.right, value, level + 1, res)
    return res

# --- Основная программа --- #
if __name__ == "__main__":
    print("Введите числа для построения дерева (кириешки для окончания):")
    root = None
    while True:
        try:
            value = input("Введите число: ")
            if value == "кириешки":
                break
            value = int(value)
            root = insert(root, value)
        except ValueError:
            print("Ошибка: введите целое число.")

    print("\nПостроенное дерево:")
    print_tree(root)

    try:
        x = int(input("\nВведите значение для поиска: "))
        if search(root, x):
            print(f"Элемент {x} найден в дереве.")
        else:
            print(f"Элемент {x} не найден.")
        print(f"Количество вхождений элемента {x}: {count_occurrences(root, x)}")
        levels = find_levels(root, x)
        print(f"Значение {x} встречается на уровнях: {levels}")
    except ValueError:
        print("Ошибка: введите целое число.")


# найти уровни вхождения всех повторяюшихся элементов (корень это нулевой уровень)
# если добавляется дублирующийся элемент ниже шестого уровня, не добавляем  