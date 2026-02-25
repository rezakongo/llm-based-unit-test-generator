from pydantic import BaseModel
from typing import Optional

class TestGeneratorState(BaseModel):
    function_to_test: str
    test_class: str
    execution_approved: Optional[bool] = False
    execution_result: Optional[str] = ""
    execution_error_report: Optional[str] = ""
    suggestions: Optional[str] = ""