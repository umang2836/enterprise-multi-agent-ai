from typing import Any,Dict,Optional,Literal
from pydantic import BaseModel,Field
class ProcessRequest(BaseModel):
    input_type: Literal["query","email","json","pdf"]="query"
    content: str=Field(...,min_length=1)
    metadata: Dict[str,Any]=Field(default_factory=dict)
    session_id: Optional[str]=None
class ProcessResponse(BaseModel):
    request_id:str
    session_id:str
    input_type:str
    agent:str
    intent:str
    response:str
    confidence:float
    human_review:bool
    retrieved_sources:list[str]
    validation:dict
    latency_ms:float
