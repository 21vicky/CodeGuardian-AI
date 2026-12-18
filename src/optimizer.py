import ast


class CodeOptimizer(ast.NodeVisitor):

    def __init__(self):
        self.suggestions = []

    def visit_Call(self, node):

        # Detect unnecessary print statements
        if isinstance(node.func, ast.Name) and node.func.id == "print":

            self.suggestions.append({
                "line": node.lineno,
                "category": "Debugging",
                "issue": "Print statement detected",
                "suggestion": "Consider using the logging module instead of print()."
            })

        # Detect eval()
        if isinstance(node.func, ast.Name) and node.func.id == "eval":

            self.suggestions.append({
                "line": node.lineno,
                "category": "Security",
                "issue": "Use of eval() detected",
                "suggestion": "Avoid eval(). Consider safer alternatives."
            })

        self.generic_visit(node)

    def visit_For(self, node):

        # Detect range(len()) pattern
        if isinstance(node.iter, ast.Call):

            if (
                isinstance(node.iter.func, ast.Name)
                and node.iter.func.id == "range"
                and len(node.iter.args) == 1
                and isinstance(node.iter.args[0], ast.Call)
                and isinstance(node.iter.args[0].func, ast.Name)
                and node.iter.args[0].func.id == "len"
            ):

                self.suggestions.append({
                    "line": node.lineno,
                    "category": "Performance",
                    "issue": "range(len()) loop detected",
                    "suggestion": "Consider using enumerate() to iterate over elements and indexes."
                })

        # Detect append inside loops
        for statement in node.body:

            if isinstance(statement, ast.Expr):

                value = statement.value

                if (
                    isinstance(value, ast.Call)
                    and isinstance(value.func, ast.Attribute)
                    and value.func.attr == "append"
                ):

                    self.suggestions.append({
                        "line": statement.lineno,
                        "category": "Optimization",
                        "issue": "List append inside loop detected",
                        "suggestion": "Consider list comprehension if the loop only builds a list."
                    })

        self.generic_visit(node)


def optimize_code(code):

    results = {
        "total_suggestions": 0,
        "suggestions": [],
        "error": None
    }

    try:

        tree = ast.parse(code)

        optimizer = CodeOptimizer()
        optimizer.visit(tree)

        results["suggestions"] = optimizer.suggestions

        results["total_suggestions"] = len(
            optimizer.suggestions
        )

    except SyntaxError as e:

        results["error"] = str(e)

    except Exception as e:

        results["error"] = str(e)

    return results