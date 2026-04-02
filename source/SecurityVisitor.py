import ast
from LibVulns import LibVulns

class SecurityVisitor(ast.NodeVisitor):

    def __init__(self):
        self.issues = []

    def report_issue(self, severity, message, line):
        self.issues.append({"severity": severity, "message": message, "line": line})

    def __str__(self):
        return f"Scan Complete: Found {len(self.issues)} potential issues."

    def visit_Call(self, node):
        # Check if the function being called is 'eval'
        if isinstance(node.func, ast.Name) and node.func.id == 'eval':
            self.report_issue("Critical", "Dangerous 'eval()' call detected", node.lineno)
        
        # Check for os.system()
        if isinstance(node.func, ast.Attribute) and node.func.attr == 'system':
            if isinstance(node.func.value, ast.Name) and node.func.value.id == 'os':
                self.report_issue("High", "Command injection risk via os.system()", node.lineno)

        # Continue traversing the rest of the tree
        self.generic_visit(node)

    def visit_Import(self, node):
        for alias in node.names:

            match = next((item for item in LibVulns.insecure_lib_imports if item["lib_name"] == alias.name), None)

            if match:
                self.report_issue(match["severity_level"], match["security_concern"], node.lineno)
        self.generic_visit(node)