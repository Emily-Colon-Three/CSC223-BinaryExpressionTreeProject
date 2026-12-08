# Can function as internal node or leaf, depending on whether left and right are None.
# Also stores reference to parent node, which is None by default unless specified.
class _Node:
    def __init__(self, element, parent: _Node = None):
        self.element = element
        self.parent = parent
        self.left = None
        self.right = None

# An outer shell which holds a node, avoiding exposing references and node data to client
# during traversal or other adjacent processes.
class Position:
    def __init__(self, container, node):
        self._container = container
        self._node = node

    def element(self):
        return self._node.element

    def left(self):
        return Position(self._container, self._node.left)

    def right(self):
        return Position(self._container, self._node.right)