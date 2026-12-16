def ping(args: list[bytes]) -> bytes:
    if not args:
        return "PONG"
    
    if len(args) == 1:
        return args[0]
    else:
        raise ValueError("wrong number of arguments for 'ping' command")