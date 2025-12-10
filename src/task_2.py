from avl_node import insert
from numbers import numbers


def find_min_value(root):
    if not root:
        return None

    current = root

    while current.left:
        current = current.left
    return current.key


if __name__ == "__main__":
    root = None

    for key in numbers:
        root = insert(root, key)

    print("Найменше значення у двійковому дереві:", find_min_value(root))
