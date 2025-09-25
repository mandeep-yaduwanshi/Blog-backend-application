# 7. Find Duplicate Elements in a List Using Dictionary
# Input: [1,2,3,2,4,5,1,6] → Duplicates: [1,2]

def find(lst):
    dict = {}
    duplicates = []

    for num in lst:
        if num in dict:
           
            dict[num] += 1
        else:
            dict[num] = 1

    return duplicates


lst = [1, 2, 3, 2, 4, 5, 1, 6]
print(find(lst))  































#  if dict[num] == 1:   
#                 duplicates.append(num)