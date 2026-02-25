from pydantic import BaseModel

class JudgeOutputStructure(BaseModel):
    problems: str
    approval: bool