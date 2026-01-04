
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


def find_min(root):
    if root is None:
        return None

    current = root
    while current.left is not None:
        current = current.left

    return current.val


if __name__ == "__main__":
    root = None
    values = [20, 10, 30, 5, 15, 25, 35, 3, 7]

    print("Додаємо значення:", values)
    for val in values:
        root = insert(root, val)

    min_value = find_min(root)
    print(f"Найменше значення в дереві: {min_value}")

    print("\n--- Додаткові тести ---")

    empty_tree = None
    print(f"Мінімум у пустому дереві: {find_min(empty_tree)}")

    single = Node(42)
    print(f"Мінімум у дереві з одним елементом: {find_min(single)}")

    right_tree = Node(10)
    right_tree = insert(right_tree, 20)
    right_tree = insert(right_tree, 30)
    print(f"Мінімум у дереві тільки з правими дітьми: {find_min(right_tree)}")
