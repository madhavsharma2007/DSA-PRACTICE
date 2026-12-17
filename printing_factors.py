# BRUTE FULL SOLUTION
num = int(input())
result = []
for i in range(1,num+1):
    if num % i == 0:
        result.append(i)
print(result)
# time complixity = O(N), space complixity = O(K) K would be the total numbers of factor


#BETTER SOLUTION (MAKE HALF OF THE NUM ONLY FACTORS COMES TILL HALF AFTER HALF ONLY NUMB IT SELF COMES)
num2 = int(input())
result2 = []
for i in range(1,(num2 // 2)+1):
    if num2 % i == 0:
        result2.append(i)
result2.append(num2)
print(result2)

#OPTIMAL SOLUTION (THIS CAN BE SOLVED BY USING THE SQRT MATHS FUNCTION)
from math import sqrt
num3 = int(input())
result3 = []
for i in range(1,int(sqrt(num3))+1):
    if num3 % i == 0:
        result3.append(i)
        if num // i != i:
            result3.append(num // i)
result3.sort()
print(result3)

    