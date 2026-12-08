from binary_expression_tree import BinaryExpressionTree

expression = "9 10 +"
basic_tree = BinaryExpressionTree()
basic_tree = basic_tree.build_tree(expression)

# Output for basic tree
print("Example 1:\n")
print("Postfix Input: ", expression)
print("Infix Output: ", basic_tree.to_infix())
print("Postfix Output: ", basic_tree.to_postfix())
print("Numerical Evaluation: ", basic_tree.evaluate())

expression = "21 7 / 3 * 12 11 - +"
complex_tree = BinaryExpressionTree()
complex_tree = complex_tree.build_tree(expression)

# Output for complex tree
print("Example 2:\n")
print("Postfix Input: ", expression)
print("Infix Output: ", complex_tree.to_infix())
print("Postfix Output: ", complex_tree.to_postfix())
print("Numerical Evaluation: ", complex_tree.evaluate())

# Input-based tree
print("Example 3 (User Input):\n")
expression = input("Enter postfix expression (include spaces): ")
user_tree = BinaryExpressionTree()
user_tree = user_tree.build_tree(expression)

print("Postfix Input: ", expression)
print("Infix Output: ", user_tree.to_infix())
print("Postfix Output: ", user_tree.to_postfix())
print("Numerical Evaluation: ", user_tree.evaluate())