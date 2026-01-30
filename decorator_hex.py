def to_hex(func):
    def wrapper(a, b):
        result = func(a, b)
        return hex(result)
    return wrapper


@to_hex
def hex_math(a, b):
    return a + b

x = int(input("First number: "))
y = int(input("Second number: "))

print("Result in HEX:", hex_math(x, y))


