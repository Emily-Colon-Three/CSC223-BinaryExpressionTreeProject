from stack import Stack
from position import Position, _Node

"""An implementation of the Binary Tree data structure, which is built with a number of
protected and public methods included, as well as the _root and _stack data members. Uses 
Stack, Position, and _Node classes.
Protected methods include _make_position() and _validate(). The former creates a new
position in the tree, based of a node given through the parameter, and the latter checks
that a Position is valid, its container not being self and it being an instance of Position.
Then, root() returns root of tree, parent(p) returns parent of a position, left(p) returns
the left node for a position, and right(p) returns the right node. is_leaf(p) returns bool
value for whether a Position represents a leaf. add_root(e) adds a root to the tree of
element e, add_left() adds left node of element e to position p, and add_right() adds a
right node of element e to a position, and all three return ValueError if there already
exists a node in that spot.
NOTE: All functions which traverse or process data from the tree starting from the root come with
the precondition that the tree is not empty. Empty trees, or incomplete ones, will generate errors."""
class BinaryExpressionTree:
    def __init__(self):
        self._root = None
        self._stack = Stack()

    # Creates a new Position which will hold node passed in as parameter. Returns the new
    # position, or None if node is None. Position's container is self.
    def _make_position(self, node) -> Position | None:
        if node is not None:
            return Position(self, node)
        else:
            return None

    # Checks that parameter p is a Position object, and that the container of it is the
    # BinaryExpressionTree object. If either condition untrue, error is raised.
    # If validation successful, method returns the node held within the position.
    def _validate(self, p):
        if not isinstance(p, Position):
            print(type(p))
            raise ValueError("Object not a Position.")
        elif p._container is not self:
            raise ValueError("Position does not belong to this tree.")
        return p._node

    # Returns root of BinaryExpressionTree.
    def root(self):
        return self._make_position(self._root)

    # parent getter which uses Position wrapper class and validation logic, returning the
    # parent of parameter p, a Position object.
    def parent(self, p):
        return self._make_position(self._validate(p).parent)

    # Gets left node for position p, with validation, returning that left node's Position.
    def left(self, p):
        return self._make_position(self._validate(p).left)

    # Same as left(p), but for right node of p.
    def right(self, p):
        return self._make_position(self._validate(p).right)

    # Determines if Position p is for an internal node. True if node of p has no left
    # or right node references, False if it does.
    def is_leaf(self, p) -> bool:
        node = self._validate(p)
        return node.left is None and node.right is None

    @staticmethod
    def is_leaf_node(node):
        return node.left is None and node.right is None

    # Adds a root for an empty BinaryExpressionTree, raising an error if not empty.
    # Creates a new node with node
    def add_root(self, node):
        if self._root is not None:
            raise ValueError("Root already exists for tree.")

        self._root = self._make_position(node)
        return self._root

    # Given Position p and element e, adds a left node to p which holds element e.
    # Raises ValueError if left node already present for Position p. Validates p.
    def add_left(self, p, e):
        node = self._validate(p)
        if node.left is not None:
            raise ValueError("Left node already exists.")

        p.left = _Node(e)
        return self._make_position(node.left)

    # Same as add_left, but for the right node of Position p.
    def add_right(self, p, e):
        node = self._validate(p)
        if node.right is not None:
            raise ValueError("Right node already exists.")

        p.right = _Node(e)
        return self._make_position(node.right)

    # The method through which a Binary Expression Tree is constructed.
    # Takes postfix expression, processes it as tokens then builds a binary tree which
    # represents it. The expression must be valid, or error raised. Returns built tree.
    def build_tree(self, expression):
        tokens = expression.split()
        if len(tokens) == 0: # Validates input
            raise ValueError("Empty expression.")

        for token in tokens:
            if token.lstrip('-').isnumeric():
                subtree = _Node(token)
                self._stack.push(subtree)

            elif token in "+-*/":
                if self._stack.size() < 2: # Operation needs two operands
                    raise ValueError("Too few operands.")
                # Most recent subtree made right tree, one just before made left
                right_tree = self._stack.pop()
                left_tree = self._stack.pop()
                operator = _Node(token)

                operator.right = right_tree
                operator.left = left_tree

                self._stack.push(operator) # New subtree for operation added back to stack

            else:
                raise ValueError("Invalid expression: token does not exist.")

        # Stack is validated as having only one subtree left, before it is popped from stack and returned.
        if self._stack.size() != 1:
            raise ValueError("Too many operands.")

        tree = BinaryExpressionTree()
        tree._root = self._stack.pop()
        return tree

    # Finds the numerical value of the expression tree via recursive algorithm; calls itself
    # until it gets to leaf, returning value in that case, then applying operations between
    # children of operator internal nodes.
    def evaluate(self) -> int | float:
        if self._root is None:
            raise ValueError("Empty expression tree.")
        node = self._root

        return self._evaluate_at(node)

    def _evaluate_at(self, node) -> int | float:
        if self.is_leaf_node(node):
            if node.element.isnumeric():
                return float(node.element)
            else:
                raise ValueError("Leaf must contain numeric element.")
        # When evaluating a non-leaf tree/subtree, combines left and right according to root operator
        else:
            operator = node.element
            left = self._evaluate_at(node.left)
            right = self._evaluate_at(node.right)

            if operator == '+':
                return left + right
            elif operator == '-':
                return left - right
            elif operator == '*':
                return left * right
            elif operator == '/':
                if right == 0:
                    raise ZeroDivisionError("Division by zero encountered.")
                return left / right
            else:
                raise ValueError("Invalid operator.")

    # A recursive function that uses the Position interface of BinaryExpression tree to navigate
    # tree and return a string ordering the left, parent, and right elements of the tree in that
    # particular order. Takes a position and, from there, arranges inorder output of subtree.
    # Note that inorder() is a basic traversal, and its output is raw and does not contain parentheses.
    def inorder(self, p):
        if self.is_leaf(p):
            return p.element()
        else:
            return self.inorder(p.left()) + ' ' + p.element() + self.inorder(p.right())

    # A recursive function that uses Positions to traverse a BinaryExpressionTree, starting from
    # Position p, specified in the parameters.
    def postorder(self, p):
        if self.is_leaf(p):
            return p.element()
        else:
            return self.postorder(p.left()) + ' ' + self.postorder(p.right()) + ' ' + p.element()

    # A recursive function which traverses a BinaryExpressionTree via the Positions to give
    # preorder string output.
    def preorder(self, p):
        if self.is_leaf(p):
            return p.element()
        else:
            return self.preorder(p.element()) + ' ' + self.preorder(p.left()) + ' ' + self.preorder(p.right())

    # A recursive function which returns string output for the inorder notation, starting from
    # Position p. Complete with parentheses, otherwise similar to inorder().
    def at_infix(self, p):
        if self.is_leaf(p):
            return str(p.element())
        else:
            left = p.left()
            right = p.right()
            return '(' + self.at_infix(left) + ' ' + p.element() + ' ' + self.at_infix(right) + ')'

    # Uses at_infix() to return infix notation for tree's expression.
    def to_infix(self):
        return self.at_infix(self.root())

    # Returns postfix notation output, as a string, for the BinaryExpressionTree.
    def to_postfix(self):
        return self.postorder(self.root()) # Traverses from root; postorder uses spaces already