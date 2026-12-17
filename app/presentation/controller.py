from ..application.dispatcher import CommandDispatcher
from .parser import parser_stream

class RedisController:
    def __init__(self,dispatcher:CommandDispatcher):
        self.dispatcher = dispatcher
        
    def handle(self, data: bytes) -> bytes:
        parsedArgs = parser_stream(data)
        responses = b""
        for request in parsedArgs:
            command = request[0]
            args = request[1:]        
            result = self.dispatcher.dispatch(command,args)
            responses.append(serialize(result))
        return responses

        
        