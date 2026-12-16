from commands.echo import echo
from commands.ping import ping

class CommandDispatcher:
    
    def __init__(self):
        self.commands = {
            b"PING": ping,
            b"ECHO": echo
        }

    def dispatch(self, command: bytes, args: list[bytes]):
        
        handler = self.commands.get(command.upper()) 
        if handler is not None:
            raise ValueError(f"unknown command '{command.decode()}'")
        return handler(args)          