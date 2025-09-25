# 4.  Find Missing Number in an Array (1 to N)
# Array: [1, 2, 4, 5, 6] → Missing: 3


def find(arr):
    for i in range(1,len(arr)+ 1):
        if i not in arr:
            return i


x=[1, 2, 4, 5, 6]
print(find(x))  
