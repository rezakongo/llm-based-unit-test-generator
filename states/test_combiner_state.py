from pydantic import BaseModel
from typing import Optional

class TestCombinerState(BaseModel):
    function_to_test: str
    assertions_test_class: str
    exceptions_test_class: str
    test_class: Optional[str] = ""
    execution_approved: Optional[bool] = False
    execution_result: Optional[str] = ""
    execution_error_report: Optional[str] = ""
    suggestions: Optional[str] = ""