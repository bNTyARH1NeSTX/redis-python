from dataclasses import dataclass

@dataclass(frozen=True)
class StatusResult:
    value:str
@dataclass(frozen=True)
class DataResult:
    value:bytes
    
@dataclass(frozen=True)
class IntResult:
    value:int