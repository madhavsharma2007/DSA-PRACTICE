#SUM OF 1 TO N NUMBERS (PARAMETRIZED WAY)
def add(sum,i,N):
    if i > N:
        print(sum)
        return
    add(sum+i,i+1,N)
add(0,1,10)
    

# FUNCTIONAL RECURSION 
def func(N):
    if N == 1:
        return 1
    return N + func(N-1)

print(func(10))

# TIME COMPLEXITY AND SPACE COMPLEXITY = O(N) for both parametrized and functional recursion