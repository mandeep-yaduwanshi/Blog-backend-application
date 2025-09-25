# 5. Find Two Numbers in an Array that Add Up to Target (Two Sum Problem)
# Input: nums = [2,7,11,15], target = 9 → Output: [0,1]

#   if dict[num] == 1:   
#                 duplicates.append(num)


nums = [2, 7, 11, 15]
target = 9
for i in range(0,len(nums)):
    for j in range(i + 1, len(nums)):
        if nums[i] + nums[j] == target:
            print([i, j])




