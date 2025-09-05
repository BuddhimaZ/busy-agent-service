from pydantic import BaseModel

from typing import Literal
from typing import List
from typing import Optional


class DevDebugLoggingModuleLevel(BaseModel):
    """
    Represents a module and its logging level.
    """
    module: str  # Name of the module
    level: Literal["NOTSET", "DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"]  # Logging level for the module

class DevDebugLoggingRequest(BaseModel):
    """
    Base class for all debug request messages.
    """
    modules: Optional[List[DevDebugLoggingModuleLevel]] = None  # Optional module name for the request
    level: Optional[Literal["NOTSET", "DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"]] = None  # Optional logging level for the request

class DevDebugLoggingSuccessResponse(BaseModel):
    """
    Represents a successful response.
    """
    modules: list[DevDebugLoggingModuleLevel]  # List of modules with their logging levels

class DevDebugLoggingErrorResponse(BaseModel):
    """
    Represents an error response.
    """
    message: str  # Error message

class DevDebugLoggingResponse(BaseModel):
    """
    Base class for all debug response messages.
    """
    success: Optional[DevDebugLoggingSuccessResponse] = None  # Successful response data
    error: Optional[DevDebugLoggingErrorResponse] = None  # Error response data