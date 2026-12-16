import re


class RESPError(Exception):
    pass

def validate_integer(result):
    if not re.fullmatch(rb"[+-]?[0-9]+", result):
        raise ValueError("Invalid integer format")

    return int(result)

def parse_line(func):
    def wrapper(data, end):
        result = data[1:end]
        consumed = end + 2
        value = func(result)

        return value, consumed

    return wrapper


def parser_stream(data):
    results = []

    while data:
        value, consumed = parse_respFirstByte(data)
        results.append(value)
        data = data[consumed:]

    return results


def parse_respFirstByte(data):
    resp_types = {
        # RESP2
        b"+": parse_simple_string,
        b"-": parse_error,
        b":": parse_integer,
        b"$": parse_bulk_string,
        b"*": parse_array,

        # RESP3
        b"_": parse_null,
        b"#": parse_boolean,
        b",": parse_double,
        b"(": parse_big_number,
     #   b"!": parse_bulk_error,
      #  b"=": parse_verbatim_string,
       # b"%": parse_map,
        #b"|": parse_attribute,
        #b"~": parse_set,
        #b">": parse_push
    }

    fb = data[:1]
    end = data.find(b"\r\n")

    if fb not in resp_types or end == -1:
        raise ValueError("Invalid RESP type")

    return resp_types[fb](data, end)


@parse_line
def parse_simple_string(result):
    return result.decode()


@parse_line
def parse_error(result):
    return RESPError(result.decode())


@parse_line
def parse_integer(result):
    result = validate_integer(result)
    if not -(2**63) <= result <= 2**63 - 1:
        raise ValueError("RESP integer out of range")

    return int(result)


# Bulk shit
def parse_bulk_string(data, end):
    length = int(data[1:end])
    
    if not re.fullmatch(rb"(-1|[0-9]+)",length):
        raise ValueError("Invalid length")
    
    start = end + 2
    if length== -1:
        return None,start
    
    result = data[start:start + length]
    consumed = start + length + 2
    
    if data[start + length:consumed] != b"\r\n":
        raise ValueError("Invalid bulk string delimeter")
    return result, consumed

def parse_array(data,end):
    length = int(data[1:end])
    if not re.fullmatch(rb"(-1|[0-9]+)",length):
        raise ValueError("Invalid length")
        
    start = end + 2
    if length== -1:
        return None,start
        
    length = int(length)
    value = []
    parsedArguments = data[start:]
    for i in range(length):
        result,consumed = parse_respFirstByte(parsedArguments)
        parsedArguments = parsedArguments[consumed:]
        value.append(result)
    return value, len(data) - len(parsedArguments)

@parse_line
def parse_null(result):
    return None  

@parse_line
def parse_boolean(result):
    boolean_types = {
    b"t": True,
    b"f": False
}
    if result not in boolean_types:
        raise ValueError("Invalid RESP")
    return boolean_types[result]

@parse_line
def parse_double(result):
    special_values = (b"inf", b"-inf", b"nan")
    if result in special_values:
        return float(result)
    if not re.fullmatch(rb"[+-]?[0-9]+(\.[0-9]+)?([eE][+-]?[0-9]+)?", result):
        raise ValueError("Invalid RESP float")
    return float(result)

@parse_line
def parse_big_number(result):
    return validate_integer(result)