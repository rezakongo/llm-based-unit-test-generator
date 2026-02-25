from pydantic import BaseModel

class CodeExecutionSchema(BaseModel):
    execution_result: str
    execution_status: bool