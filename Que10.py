# 10. Move all 0's at last without changing the order.    
# Input: [0, 3, 12, 0, 4, 9, 0] → Duplicates: [3, 12, 4, 9, 0, 0, 0]

def move(arr):
    result = [] 
    count= 0 

    for num in arr:
        if num != 0:
            result.append(num)
        else:
            count += 1

    for i in range(0,count):
        result.append(0)

    return result



arr = [0, 3, 12, 0, 4, 9, 0]
print(move(arr)) 


    