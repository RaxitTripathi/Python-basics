def debug(func):
    def wrapper(*args,**kwargs):
        args_value=', '.join(str(arg) for arg in args)
        kwargs_value=', '.join(f"{k}={v}" for k,v in kwargs.items())
        print(f"calling:{func.__name__} with args {args_value} and kwargs {kwargs_value}")

        return func(*args,**kwargs)
    
    return wrapper

@debug
def greet(name, age=None):
    print(f"Hello {name}")

greet("Raxit", age=20)


# This is a debugging decorator.

# func → the original function being decorated.

# wrapper → logs the arguments passed before calling the function.

# args_value → converts positional arguments into a string.

# kwargs_value → converts keyword arguments into a string.

# print(...) → logs which function is being called with what values.

# return func(*args, **kwargs) → finally calls the real function with the same arguments.