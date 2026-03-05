from pydantic import BaseModel

class FixRequest(BaseModel):
    file: str


class PRRequest(BaseModel):
    file: str
    code: str