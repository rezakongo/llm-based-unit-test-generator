from safeexecute import execute_python_code

from schemas import CodeExecutionSchema
from utils import check_execution_status

def execute_test_code(function_to_test: str, test_class:str , working_dir: str = None) -> CodeExecutionSchema:
    run_code = """
if __name__ == "__main__":
    pytest.main([__file__, "-v"])
"""
    
    code = f"{function_to_test}\n{test_class}\n{run_code}"
    result = execute_python_code(code=code, working_directory=working_dir)

    status = check_execution_status(result)

    return CodeExecutionSchema(
        execution_result=result,
        execution_status=status
    )


