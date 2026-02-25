def check_execution_status(execution_output: str) -> bool:
    """
    Analyzes a raw execution output string to determine if it was a success or error.
    This is a heuristic based on the presence of error keywords.
    
    Args:
        execution_output: The complete combined stdout/stderr string from execution.
    
    Returns:
        A dictionary with 'status' ('success' or 'error') and a 'message'.
        For 'success', message is the cleaned output. For 'error', it's the error detail.
    """
    # Clean the output for analysis
    output_stripped = execution_output.strip()
    
    # Heuristic 1: The most definitive sign of a Python error
    if "Traceback" in output_stripped:
        return False
    
    # Heuristic 2: Other common error indicators (case-insensitive)
    import re
    error_patterns = [
        r'^SyntaxError:', r'^NameError:', r'^TypeError:', r'^IndexError:',
        r'^File ".*?", line \d+',  # Matches generic file/line error reports
        r'Error:', r'Exception:',   # General catches
        r'Code Execution Failed'
    ]
    
    # Check first few lines for error patterns
    first_lines = '\n'.join(output_stripped.split('\n')[:3])
    for pattern in error_patterns:
        if re.search(pattern, first_lines, re.IGNORECASE):
            return False
    
    # Heuristic 3: Empty output might indicate a silent crash or no-op
    if not output_stripped:
        return True
    
    # If none of the above matched, assume success
    return True