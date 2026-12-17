#METHOD 1 HERE store frequency in dictionary
nums = [5,6,7,7,1,9,111,1,1,5,1,1]
frequency_map = {}
for i in range(0,len(nums)):
    if nums[i] in frequency_map:
        frequency_map[nums[i]] += 1
    else:
        frequency_map[nums[i]] = 1
print(frequency_map)

#time complexity = O(1)

#METHOD 2 HASH MAP OR HASH MAPPING
nums2 = [5,6,7,7,1,9,111,1,1,5,1,1]
hash_map = {}
n = len(nums2)
for i in range(0,n):
    hash_map[nums2[i]] = hash_map.get(nums2[i],0)+1
print(hash_map)
# .get is one of the best things makes this question that much easy
# time complexity and space complexity O(1)