# RECURSION -->  WHEN A FUNCTION CALLS ITSELF
# printing anirudh for 4 times .

#HEAD RECURSION:
def function():
    if count == 4:
        return
    print("anirudh")
    count += 1
    function()

#TAIL RECURSION:
def function2():
    if count2 == 4:
        return
    count2 += 1
    function2()
    print("Sagrika")


# TIME COMPLEXITY --> O(N+1) ~ O(N)
# SPACE COMPLEXITY --> O(N+1) ~ O(N)
