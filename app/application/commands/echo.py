def echo(args: list[bytes]) -> bytes:

    
    if len(args) == 1:
        return args[0]
    else:
        raise ValueError("wrong number of arguments for 'ping' command")