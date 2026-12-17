# PRESTORING VALUES INTO SAME STRUCTURE LIKE LIST/DICTIONARY/SETS AND THE FECTCHING IT.
#HOW MANY TIMES M INVOLES IN N
n = [5,3,2,2,1,5,5,7,5,10]
m = [10,111,1,9,5,67,2]
for num in m:
    count = 0
    for x in n:
       if x == num:
           count += 1
    print(count) 

# time complexity O(m*n) and space complexity O(1).


#OPTIMAL SOLUTION
n = [5, 3, 2, 2, 1, 5, 5, 7, 5, 10]
m = [10, 111, 1, 9, 5, 67, 2]

hash_list = [0] * 11

for num in n:
    hash_list[num] += 1

for num in m:
    if num < 0 or num > 10:  # Changed 'and' to 'or'
        print(0)
    else:
        print(hash_list[num])
