import ast

def count_test_statements(code: str) -> tuple[int, int]:
    """
    Count the number of assertions and exception tests in pytest code.
    
    Returns:
        tuple: (assertion_count, exception_count)
    """
    tree = ast.parse(code)
    
    assertion_count = 0
    exception_count = 0
    
    for node in ast.walk(tree):
        # Count assert statements
        if isinstance(node, ast.Assert):
            assertion_count += 1
        
        # Count pytest.raises calls
        elif isinstance(node, ast.With):
            for item in node.items:
                if isinstance(item.context_expr, ast.Call):
                    # Check for pytest.raises() or raises() (if imported from pytest)
                    func = item.context_expr.func
                    if isinstance(func, ast.Attribute):
                        # Check for pytest.raises
                        if func.attr == 'raises' and (
                            isinstance(func.value, ast.Name) and func.value.id == 'pytest' or
                            isinstance(func.value, ast.Attribute) and func.value.attr == 'pytest'
                        ):
                            exception_count += 1
                    elif isinstance(func, ast.Name):
                        # Check for direct 'raises' name (if imported from pytest)
                        if func.id == 'raises':
                            exception_count += 1
    
    return assertion_count, exception_count