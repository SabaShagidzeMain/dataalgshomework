# Implement rebalance(node) using the four-case decision table, and insert(node, key) that:
# • inserts recursively as in a BST and ignores duplicates
# • stores the result of every recursive call in node.left or node.right
# • updates the height, then returns rebalance(node)
# Insert the keys 1 to 7 in increasing order and print the root, the height and the in-order list.


class AVLNode:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None
        self.height = 1


def height(node):
    return node.height if node is not None else 0


def update_height(node):
    node.height = 1 + max(height(node.left), height(node.right))
    return node.height


def balance_factor(node):
    if node is None:
        return 0
    return height(node.left) - height(node.right)


def rotate_right(y):
    x = y.left
    t2 = x.right
    x.right = y
    y.left = t2
    update_height(y)
    update_height(x)
    return x


def rotate_left(x):
    y = x.right
    t2 = y.left
    y.left = x
    x.right = t2
    update_height(x)
    update_height(y)
    return y


def rebalance(node):
    """
    Restore the AVL invariant at `node` using the four-case decision table.
    Returns the new root of this subtree.
    """
    update_height(node)
    bf = balance_factor(node)

    # ---- Left-heavy ----
    if bf > 1:
        if balance_factor(node.left) >= 0:
            # LL case: single right rotation
            return rotate_right(node)
        else:
            # LR case: left rotate the left child, then right rotate
            node.left = rotate_left(node.left)
            return rotate_right(node)

    # ---- Right-heavy ----
    if bf < -1:
        if balance_factor(node.right) <= 0:
            # RR case: single left rotation
            return rotate_left(node)
        else:
            # RL case: right rotate the right child, then left rotate
            node.right = rotate_right(node.right)
            return rotate_left(node)

    # already balanced
    return node


def insert(node, key):
    """
    Insert `key` into the AVL tree rooted at `node`.
    Duplicates are ignored. Returns the new root of the subtree.
    """
    # 1. BST insertion
    if node is None:
        return AVLNode(key)

    if key < node.key:
        node.left = insert(node.left, key)
    elif key > node.key:
        node.right = insert(node.right, key)
    else:
        return node          # duplicate → no change, no rebalance needed

    # 2. update height, 3. rebalance
    update_height(node)
    return rebalance(node)


# Test: insert 1..7 in increasing order
def inorder(node, out=None):
    if out is None:
        out = []
    if node is not None:
        inorder(node.left, out)
        out.append(node.key)
        inorder(node.right, out)
    return out


if __name__ == "__main__":
    root = None
    for k in range(1, 8):
        root = insert(root, k)

    print("Root:", root.key)                 
    print("Height:", height(root))           
    print("In-order:", inorder(root))        