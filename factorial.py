# finding th factorial by using recursion
def func(N):
    if N == 1 or N == 0:
        return 1
    return N * func(N-1)
print(func(5))

#by using the for loop
n = int(input())
result = 1
for i in range(1,n+1):
    result = result * i
print(result)

# time complexity = O(N)
# space complexity = O(N) => stack space