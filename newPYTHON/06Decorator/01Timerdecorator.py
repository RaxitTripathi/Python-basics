import time

def timer(func):
    def wrapper(*args,**kwargs):
        start=time.time()    #Start measuring time
        result=func(*args,**kwargs)   #Call the original fucntion
        end=time.time()     #End measuring time
        print(f"{func.__name__} ran  in {end-start} time")
        return result
    return wrapper     

@timer
def example_function(n):
    time.sleep(n)

example_function(5)    
