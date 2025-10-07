def filter_func(a):
    return a>2

l=[1,2,3,4,5,6]
newl=list(filter(filter_func,l))
print(newl)