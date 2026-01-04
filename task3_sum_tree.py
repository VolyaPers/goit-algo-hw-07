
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


def sum_tree(root):
    if root is None:
        return 0

    return root.val + sum_tree(root.left) + sum_tree(root.right)


if __name__ == "__main__":
    root = None
    values = [20, 10, 30, 5, 15, 25, 35, 3, 7]

    print("Додаємо значення:", values)
    for val in values:
        root = insert(root, val)

    total = sum_tree(root)
    print(f"Сума всіх значень в дереві: {total}")
    print(f"Перевірка (sum списку): {sum(values)}")

    print("\n--- Додаткові тести ---")

    empty_tree = None
    print(f"Сума у пустому дереві: {sum_tree(empty_tree)}")

    single = Node(42)
    print(f"Сума у дереві з одним елементом: {sum_tree(single)}")

    negative_tree = None
    neg_values = [10, -5, 20, -3, 7]
    for val in neg_values:
        negative_tree = insert(negative_tree, val)
    print(f"Сума у дереві з від'ємними числами {neg_values}: {sum_tree(negative_tree)}")
    print(f"Перевірка: {sum(neg_values)}")
