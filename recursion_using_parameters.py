#RECUSION USING PARAMETERS
def func(x, n):
    if n == 0:
        return
    print(x)
    func(x, n-1)

func(15, 4)

# PRITING THE 1 TO N USING RECURSION.
#(HEAD RECURSION)
print("Head Recursion")
def printi(i, N):
    if i > N:
        return
    print(i)
    printi(i+1 ,N)
printi(1,4)

#(TAIL RECURSION)
print("Tail Recursion N to 1")
def prnt(i,N):
    if i > N:
        return
    prnt(i+1,N)
    print(i)
prnt(1,4)

print("PRITING N TO 1 USING HEAD RECURSION")
def prn(N):
    if N == 0:
        return
    print(N)
    prn(N-1)
prn(4)
