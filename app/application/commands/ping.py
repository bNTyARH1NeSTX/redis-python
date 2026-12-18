from ..output_dto.results import StatusResult, DataResult

def ping(args: list[bytes]) -> bytes:
    if not args:
        return StatusResult(value= "PONG")
    
    if len(args) == 1:
        return DataResult(value=args[0])
    else:
        raise ValueError("wrong number of arguments for 'ping' command")