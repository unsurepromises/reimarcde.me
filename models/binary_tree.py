class BinaryNode:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


class BinaryTree:
    def __init__(self):
        self.root = None

    def insert(self, value):
        if not self.root:
            self.root = BinaryNode(value)
        else:
            self._insert_recursive(self.root, value)

    def _insert_recursive(self, node, value):
        if value < node.value:
            if node.left is None:
                node.left = BinaryNode(value)
            else:
                self._insert_recursive(node.left, value)
        else:
            if node.right is None:
                node.right = BinaryNode(value)
            else:
                self._insert_recursive(node.right, value)

    def search(self, root, key):
        if root is None or root.value == key:
            return root
        if key < root.value:
            return self.search(root.left, key)
        return self.search(root.right, key)

    def post_traversal(self, start, traversal=None):
        vals = []

        def _traverse(node):
            if node:
                _traverse(node.left)
                _traverse(node.right)
                vals.append(str(node.value))

        _traverse(start)
        return ", ".join(vals)

    def _min_value_node(self, node):
        current = node
        while current.left is not None:
            current = current.left
        return current

    def delete_node(self, root, key):
        if root is None:
            return root

        # navigate down the tree
        if key < root.value:
            root.left = self.delete_node(root.left, key)
        elif key > root.value:
            root.right = self.delete_node(root.right, key)
        else:
            # case 1 and 2: 0 or 1 child
            if root.left is None:
                return root.right
            elif root.right is None:
                return root.left

            # case 3: 2 children
            successor = self._min_value_node(root.right)
            root.value = successor.value
            root.right = self.delete_node(root.right, successor.value)

        return root

    def get_inorder(self, node, result=None):
        if result is None:
            result = []
        if node:
            self.get_inorder(node.left, result)
            result.append(node.value)
            self.get_inorder(node.right, result)
        return result

    def get_inorder_list(self):
        return self.get_inorder(self.root)

    def to_dict(self, node=None, is_root=True):
        if is_root:
            node = self.root
        if not node:
            return None
        return {
            'value': node.value,
            'left': self.to_dict(node.left, False),
            'right': self.to_dict(node.right, False)
        }
