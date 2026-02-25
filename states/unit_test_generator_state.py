from pydantic import BaseModel
from typing import Optional, Annotated

class UnitTestGeneratorState(BaseModel):
    function_to_test: Optional[str] = ""
    test_class: Optional[str] = ""
    assertions_test_class: Optional[str] = ""
    exceptions_test_class: Optional[str] = ""
    execution_result : Optional[str] = ""
    suggestions: Optional[str] = ""
    bfcr_rate: Optional[float] = 0
    bfcr_criticism : Optional[str] = ""
    tic_rate : Optional[float] = 0
    tic_criticism : Optional[str] = ""
    exceptions_rate : Optional[float] = 0
    ipr_rate : Optional[float] = 0
    ipr_criticism : Optional[str] = ""
    judgement_problems: Optional[str] = ""
    judgement_approval: Optional[bool] = False
    reflect: Optional[str] = ""
    