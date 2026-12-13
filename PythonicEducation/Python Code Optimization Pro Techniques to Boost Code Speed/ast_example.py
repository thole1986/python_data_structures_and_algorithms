import ast
import astpretty

code = """
def my_addition(a, b):
    result = a + b
    return result
"""

# Parse the code into an AST
tree = ast.parse(code)

# Print the AST in a pretty format
astpretty.pprint(tree)
