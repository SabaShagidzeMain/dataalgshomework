# Add one print statement to each branch of rebalance() that reports the case and the key of the unbalanced node, for example "LL at 30". Run the four three-key sequences and check that:
# • each sequence triggers exactly one rebalancing
# • the reported case matches its name
# • the final root is always 20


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
    update_height(node)
    bf = balance_factor(node)

    if bf > 1:
        if balance_factor(node.left) >= 0:
            print(f"LL at {node.key}")          
            return rotate_right(node)
        else:
            print(f"LR at {node.key}")
            node.left = rotate_left(node.left)
            return rotate_right(node)

    if bf < -1:
        if balance_factor(node.right) <= 0:
            print(f"RR at {node.key}")
            return rotate_left(node)
        else:
            print(f"RL at {node.key}")
            node.right = rotate_right(node.right)
            return rotate_left(node)

    return node


def insert(node, key):
    if node is None:
        return AVLNode(key)
    if key < node.key:
        node.left = insert(node.left, key)
    elif key > node.key:
        node.right = insert(node.right, key)
    else:
        return node
    update_height(node)
    return rebalance(node)

def inorder(node, out=None):
    if out is None:
        out = []
    if node is not None:
        inorder(node.left, out)
        out.append(node.key)
        inorder(node.right, out)
    return out


sequences = [
    ("LL", [30, 20, 10]),
    ("RR", [10, 20, 30]),
    ("LR", [30, 10, 20]),
    ("RL", [10, 30, 20]),
]

for name, keys in sequences:
    print(f"\n{name} sequence: insert {keys}")
    root = None
    for k in keys:
        root = insert(root, k)
    print(f"Final root: {root.key}, height: {height(root)}, inorder: {inorder(root)}")