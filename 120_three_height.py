def main():
    class Node:
        def __init__(self, value):
            self.value = value
            self.left = None
            self.right = None

    def insert(root, value):
        if not root:
            return Node(value)
        if value < root.value:
            root.left = insert(root.left, value)
        elif value > root.value:
            root.right = insert(root.right, value)
        return root

    def height(node):
        if not node:
            return 0
        return 1 + max(height(node.left), height(node.right))

    root = None
    for x in map(int, input().split()):
        if x == 0:
            break
        root = insert(root, x)

    print(height(root))


if __name__ == "__main__":
    main()
