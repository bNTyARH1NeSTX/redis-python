from ..application.dispatcher import CommandDispatcher
from .parser import parser_stream

class RedisController:
    def __init__(self,dispatcher:CommandDispatcher):
        self.dispatcher = dispatcher
        
    def handle(self, data: bytes) -> bytes:
        parsedArgs = parser_stream(data)
        
        return self.dispatcher(parsedArgs)
        