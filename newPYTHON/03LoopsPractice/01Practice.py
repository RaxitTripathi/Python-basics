#count +ve number of given list

numbers=[1,-2,-3,-4,5,6,-7,-8,9,10]
totalCount=0
for count in numbers:
    if count>0:
        totalCount+=1
print("Total positive numbers in given list=",totalCount)        