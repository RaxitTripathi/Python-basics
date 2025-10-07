# Problem: Implement a decorator that caches the return values of a function,
# so that when it’s called with the same arguments,
# the cached value is returned instead of re-executing the function.

import time

def cache(func):
    cache_value={}
    print(cache_value)
    def wrapper(*args):
        if args in cache_value:
            return cache_value[args]
        result=func(*args)
        cache_value[args]=result
        return result
    return wrapper

@cache
def long_running_function(num1,num2):
    time.sleep(3)
    return num1+num2

print(long_running_function(1,2))  #It will took 3 sec to execute
print(long_running_function(1,2))  #Now it will give answer in an instant bcoz it has same answer as previous
print(long_running_function(1,9))  #Again it will took 3 sec bcoz it is fresh value    



# Final Timeline

# Program starts → decorator runs → {} printed.
# Call (1,2) → slow (3 sec) → result cached.
# Call (1,2) again → instant (cache hit).
# Call (1,9) → slow (3 sec) → result cached.