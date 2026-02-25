import re
import ast

def extract_function_name(code: str) -> str:
    """
    Extract the function name from Python function code.
    
    Args:
        code (str): The function code as a string
        
    Returns:
        str: The function name, or empty string if not found
    """
    try:
        tree = ast.parse(code)
        for node in ast.walk(tree):
            if isinstance(node, ast.FunctionDef):
                return node.name
    except (SyntaxError, ValueError):
        pass
    
    patterns = [
        r'^\s*def\s+([a-zA-Z_][a-zA-Z0-9_]*)\s*\(',
        r'^\s*async\s+def\s+([a-zA-Z_][a-zA-Z0-9_]*)\s*\(',
        r'class\s+([a-zA-Z_][a-zA-Z0-9_]*)\s*[(:]'  # Also handles classes
    ]
    
    lines = code.strip().split('\n')
    for line in lines:
        line = line.strip()
        for pattern in patterns:
            match = re.match(pattern, line)
            if match:
                return match.group(1)
    
    if 'lambda' in code:
        return 'lambda'
    
    return ""