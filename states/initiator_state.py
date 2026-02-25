from pydantic import BaseModel
from typing import Optional

class InitiatorState(BaseModel):
    function_to_test: str
    function_name: Optional[str] = None
    test_class: Optional[str] = None