from abc import ABC, abstractmethod
from pydantic import BaseModel
from typing import Any, Dict, Optional
from enum import Enum

class ToolStatus(str, Enum):
    SUCCESS = "success"
    FAILURE = "failure"
    TIMEOUT = "timeout"

class ToolInput(BaseModel):
    tool_name: str
    params:    Dict[str, Any]
    agent_id:  str
    job_id:    str
    lead_id:   Optional[str] = None

class ToolOutput(BaseModel):
    tool_name:  str
    status:     ToolStatus
    data:       Optional[Any]   = None
    error:      Optional[str]   = None
    latency_ms: Optional[float] = None

class BaseTool(ABC):
    name:            str
    description:     str
    timeout_seconds: int = 30

    @abstractmethod
    async def execute(self, params: Dict[str, Any]) -> ToolOutput:
        pass

    @abstractmethod
    def validate_params(self, params: Dict[str, Any]) -> bool:
        pass