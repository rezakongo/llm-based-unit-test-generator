from pydantic import BaseModel

class CriticOutputStructure(BaseModel):
    criticism: str
    grade: float