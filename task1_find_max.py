
class Node:
    def __init__(self, key):
        self.left = None
        self.right = None
        self.val = key


def insert(root, key):
    if root is None:
        return Node(key)

    if key < root.val:
        root.left = insert(root.left, key)
    else:
        root.right = insert(root.right, key)

    return root


def find_max(root):
    if root is None:
        return None

    current = root
    while current.right is not None:
        current = current.right

    return current.val


if __name__ == "__main__":
    root = None
    values = [20, 10, 30, 5, 15, 25, 35, 3, 7]

    print("Додаємо значення:", values)
    for val in values:
        root = insert(root, val)

    max_value = find_max(root)
    print(f"Найбільше значення в дереві: {max_value}")

    print("\n--- Додаткові тести ---")

    empty_tree = None
    print(f"Максимум у пустому дереві: {find_max(empty_tree)}")

    single = Node(42)
    print(f"Максимум у дереві з одним елементом: {find_max(single)}")

    left_tree = Node(100)
    left_tree = insert(left_tree, 50)
    left_tree = insert(left_tree, 25)
    print(f"Максимум у дереві тільки з лівими дітьми: {find_max(left_tree)}")
