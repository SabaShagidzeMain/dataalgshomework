# Implement rotate_right(y) and rotate_left(x).
# Each function must:
# • relink the two nodes and move the middle subtree t2
# • update the heights of the two nodes in the correct order
# • return the new root of the subtree
# The test builds the LL and RR chains by hand and rotates them once.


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
    """
    Right rotation around y.

        y                x
       / \              / \
      x   C    --->    A   y
     / \                  / \
    A   B                B   C

    y is the unbalanced (left-heavy) node; x = y.left becomes the new root.
    """
    x = y.left
    t2 = x.right

    # relink
    x.right = y
    y.left = t2

    # update heights bottom-up: y is now lower, so update y first
    update_height(y)
    update_height(x)

    return x      


def rotate_left(x):
    """
    Left rotation around x.

      x                  y
     / \                / \
    A   y      --->    x   C
       / \            / \
      B   C          A   B

    x is the unbalanced (right-heavy) node; y = x.right becomes the new root.
    """
    y = x.right
    t2 = y.left

    # relink
    y.left = x
    x.right = t2

    # update heights bottom-up: x is now lower, so update x first
    update_height(x)
    update_height(y)

    return y

def build_LL_with_t2():
    """
            30
           /
         20
        /  \
      10    25     ← 25 is t2
    """
    a = AVLNode(30)
    b = AVLNode(20)
    c = AVLNode(10)
    d = AVLNode(25)
    a.left = b
    b.left = c
    b.right = d
    update_height(c)  # 1
    update_height(d)  # 1
    update_height(b)  # 2
    update_height(a)  # 3
    return a

root = build_LL_with_t2()
print("before: root =", root.key, "balance =", balance_factor(root))  # 30, 2

root = rotate_right(root)
print("after:  root =", root.key)              # 20
print("left =", root.left.key)                 # 10
print("right =", root.right.key)               # 30
print("right.left (t2) =", root.right.left.key) # 25  ← t2 moved here
print("height =", root.height, "balance =", balance_factor(root))  # 3? no → 3? check