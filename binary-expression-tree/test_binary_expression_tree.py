import unittest
from binary_expression_tree import BinaryExpressionTree

# Builds a basic tree consisting of 2 operands and an operator, checks that it was built
# correctly and that nodes are in place.
class BuildingTreeTest(unittest.TestCase):
    def setUp(self):
        self.tree = BinaryExpressionTree()
        self.tree = self.tree.build_tree("2 5 +")

    def test_build(self):
        self.assertIsInstance(self.tree, BinaryExpressionTree)
        self.assertIsNotNone(self.tree.root())

        p = self.tree.root()
        left = self.tree.left(p)
        right = self.tree.right(p)

        self.assertEqual(p.element(), '+') # root should be operator
        self.assertEqual(left.element(), '2')
        self.assertEqual(right.element(), '5')

    def test_build_bigger(self):
        self.tree = BinaryExpressionTree()
        self.tree = self.tree.build_tree("2 5 4 + -")

        root = self.tree.root()
        self.assertEqual(root.element(), '-')

    def test_build_special_cases(self):
        self.tree = BinaryExpressionTree()
        self.tree = self.tree.build_tree("5 -8 +") # '-8' should be counted as single operand

        self.assertEqual('-8', self.tree._root.right.element)

# Attempts to build BinaryExpressionTree with invalid postfix input, tests for errors raised.
class InvalidInputBuildTree(unittest.TestCase):
    def setUp(self):
        self.tree = BinaryExpressionTree()

    def test_invalid_cases(self):
        with self.assertRaises(ValueError):
            self.tree.build_tree("2 5 + 7") # Wrong order
        with self.assertRaises(ValueError):
            self.tree.build_tree("2 5 7 +") # Too many operands
        with self.assertRaises(ValueError):
            self.tree.build_tree("1 2 * 3 + -") # Too many operators
        with self.assertRaises(ValueError):
            self.tree.build_tree("2 13 @") # Invalid operator token

# Tests the evaluate() method, first with different valid cases, then with a case containing
# division by zero, which is expected to return ZeroDivisionError. Results validated.
class EvaluateTreeTest(unittest.TestCase):
    def setUp(self):
        self.tree1 = BinaryExpressionTree()
        self.tree1 = self.tree1.build_tree("9 2 /")
        self.tree2 = BinaryExpressionTree()
        self.tree2 = self.tree2.build_tree("8 7 3 - /")
        self.tree3 = BinaryExpressionTree()
        self.tree3 = self.tree3.build_tree("6 3 * 3 +")
        self.tree4 = BinaryExpressionTree()
        self.tree4 = self.tree4.build_tree("5")

    def test_cases(self):
        self.assertEqual(4.5, self.tree1.evaluate())
        self.assertEqual(2, self.tree2.evaluate())
        self.assertEqual(21, self.tree3.evaluate())
        self.assertEqual(5, self.tree4.evaluate())

    def test_divide_by_zero(self):
        self.tree = BinaryExpressionTree()
        self.tree = self.tree.build_tree("9 0 /")
        with self.assertRaises(ZeroDivisionError):
            self.tree.evaluate()

# Builds trees of two differing complexities, then tests their infix output.
class InfixOutputTest(unittest.TestCase):
    def setUp(self):
        self.tree1 = BinaryExpressionTree()
        self.tree1 = self.tree1.build_tree("5 8 +")
        self.tree2 = BinaryExpressionTree()
        self.tree2 = self.tree2.build_tree("20 5 / 3 2 + -")
    def test_infix(self):
        self.assertEqual("(5 + 8)", self.tree1.to_infix())
        self.assertEqual("((20 / 5) - (3 + 2))", self.tree2.to_infix())

# Builds two trees, converts to postfix output; should equal the postfix input used to build tree.
class PostfixOutputTest(unittest.TestCase):
    def setUp(self):
        self.tree1 = BinaryExpressionTree()
        self.tree1 = self.tree1.build_tree("5 8 +")
        self.tree2 = BinaryExpressionTree()
        self.tree2 = self.tree2.build_tree("20 5 / 3 2 + -")
    def test_postfix(self):
        self.assertEqual("5 8 +", self.tree1.to_postfix())
        self.assertEqual("20 5 / 3 2 + -", self.tree2.to_postfix())