# Reversing the the array given to them
# nums = [5, 7, 3, 2, 6, 1, 5, 9]
# rev = []
# for i in range(len(nums)-1,-1,-1):
#     rev.append(nums[i])
# print(rev)

# By using recursion
# nums = [5, 7, 3, 2, 6, 1, 5, 9]

# def func(nums, left, right):
#     if left >= right:  # Using >= avoids an unnecessary self-swap when left == right
#         return
#     nums[left], nums[right] = nums[right], nums[left]
#     func(nums, left + 1, right - 1)

# def reverArray(nums, left, right):
#     func(nums, left, right)
#     return nums

# print(reverArray(nums, 1, 5))  

# by using the for loop
nums = [5, 7, 3, 2, 6, 1, 5, 9]
def reverlist(nums, left, right):
    while left < right:
        nums[left], nums[right] = nums[right], nums[left]
        left += 1
        right -= 1
    return nums
print(reverlist(nums,2,4))
