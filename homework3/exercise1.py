# Write the AVLNode class with the attributes key, left, right and height. A new node is a leaf, so its height starts at 1. Then write three helper functions:
# • height(node), which returns 0 for None
# • update_height(node), which recomputes the height from the children
# • balance_factor(node), which returns left height minus right height

class AVLNode:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None
        self.height = 1          # a new node is a leaf → height 1


def height(node):
    """Height of a node; 0 for None (empty tree)."""
    return node.height if node is not None else 0


def update_height(node):
    """Recompute height from children: 1 + max(left, right)."""
    node.height = 1 + max(height(node.left), height(node.right))
    return node.height


def balance_factor(node):
    """Left height minus right height. >1 → left-heavy, <-1 → right-heavy."""
    if node is None:
        return 0
    return height(node.left) - height(node.right)

