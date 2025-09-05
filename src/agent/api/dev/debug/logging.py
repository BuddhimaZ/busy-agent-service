import logging

from fastapi import APIRouter
from fastapi.responses import JSONResponse

from . import types

router = APIRouter()

@router.post("/", response_model=types.DevDebugLoggingResponse)
async def post_logging(
        request: types.DevDebugLoggingRequest
) -> JSONResponse:
    """
    Handle logging level changes for modules.
    """
    # If no modules are specified, set the root logger level
    if request.modules is None or len(request.modules) == 0:
        if request.level is not None:
            logger_dict = logging.Logger.manager.loggerDict
            registered_loggers = [name for name in logger_dict if isinstance(logger_dict[name], logging.Logger) and name.startswith("src.app.")]

            modules = []

            for name in registered_loggers:
                logging.getLogger(name).setLevel(request.level)
                modules.append(types.DevDebugLoggingModuleLevel(module=name, level=request.level))

            success_response = types.DevDebugLoggingResponse(
                success=types.DevDebugLoggingSuccessResponse(modules=modules)
            )
            return JSONResponse(
                status_code=200,
                content=success_response.model_dump(exclude_none=True)
            )
        else:
            error_response = types.DevDebugLoggingResponse(
                error=types.DevDebugLoggingErrorResponse(message="No modules or level specified")
            )
            return JSONResponse(
                status_code=400,
                content=error_response.model_dump(exclude_none=True)
            )

    # If modules are specified, set their logging levels
    updated_modules = []
    for module in request.modules:
        try:
            logger = logging.getLogger(module.module)
            logger.setLevel(module.level)
            updated_modules.append(types.DevDebugLoggingModuleLevel(module=module.module, level=module.level))
        except Exception as e:
            error_response = types.DevDebugLoggingResponse(
                error=types.DevDebugLoggingErrorResponse(message=str(e))
            )
            return JSONResponse(
                status_code=500,
                content=error_response.model_dump(exclude_none=True)
            )

    success_response = types.DevDebugLoggingResponse(
        success=types.DevDebugLoggingSuccessResponse(modules=updated_modules)
    )
    return JSONResponse(
        status_code=200,
        content=success_response.model_dump(exclude_none=True)
    )

@router.get("/", response_model=types.DevDebugLoggingResponse)
async def get_logging() -> JSONResponse:
    """
    Get the current logging levels for all registered modules.
    """
    logger_dict = logging.Logger.manager.loggerDict
    registered_loggers = [name for name in logger_dict if isinstance(logger_dict[name], logging.Logger) and name.startswith("src.app.")]

    modules = []
    for name in registered_loggers:
        level = logging.getLogger(name).level
        level_name = logging.getLevelName(level)
        modules.append(types.DevDebugLoggingModuleLevel(module=name, level=level_name))

    success_response = types.DevDebugLoggingResponse(
        success=types.DevDebugLoggingSuccessResponse(modules=modules)
    )
    return JSONResponse(
        status_code=200,
        content=success_response.model_dump(exclude_none=True)
    )