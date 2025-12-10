from avl_node import insert
from numbers import numbers


def find_max_value(root):
    if not root:
        return None

    current = root

    while current.right:
        current = current.right
    return current.key


if __name__ == "__main__":
    root = None

    for key in numbers:
        root = insert(root, key)

    print("Найбільше значення у двійковому дереві:", find_max_value(root))
