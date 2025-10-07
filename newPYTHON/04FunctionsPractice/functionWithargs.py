def intro(*args):
    print("Argument:",*args)
    print("Argument:",args)

def addNum(*num):
    total=0
    for no in num:
        total+=no
    return total        


intro("Hello","World","Its","Python")     
print(addNum(45,5,10))