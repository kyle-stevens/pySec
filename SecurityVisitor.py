import ast

class SecurityVisitor(ast.NodeVisitor):
    def visit_Call(self, node):
        # Check if the function being called is 'eval'
        if isinstance(node.func, ast.Name) and node.func.id == 'eval':
            print(f"[!] Critical: Dangerous 'eval()' call detected at line {node.lineno}")
        
        # Continue traversing the rest of the tree
        self.generic_visit(node)