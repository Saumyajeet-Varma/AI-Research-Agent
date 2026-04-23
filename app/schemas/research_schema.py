from pydantic import BaseModel
from langchain_core.output_parsers import PydanticOutputParser

class ResearchResponse(BaseModel):
    topic: str
    summary: str
    sources: list[str]
    tools_used: list[str]

parser = PydanticOutputParser(pydantic_object=ResearchResponse)