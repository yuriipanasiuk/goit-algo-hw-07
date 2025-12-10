from avl_node import insert
from numbers import numbers


def sum_tree(root):
    if not root:
        return 0

    return root.key + sum_tree(root.left) + sum_tree(root.right)


if __name__ == "__main__":
    root = None

    for key in numbers:
        root = insert(root, key)

    print("Суму всіх значень у  двійковому дереві:", sum_tree(root))
