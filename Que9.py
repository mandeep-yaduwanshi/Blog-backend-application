# 9. From a list Find Second Largest Number.
lst=[1,35,2,9,3,30]
largest=0
Secondlargest=0
for i in lst:
    if largest<i:
        Secondlargest=largest
        largest=i

    elif Secondlargest<i :
        Secondlargest=i

print(Secondlargest)

