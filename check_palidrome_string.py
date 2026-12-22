# if you read from front or read from the behind it will make the sense same .

#Loop Method.
def is_palindrome(s):
    left = 0
    right = len(s) - 1

    while left < right:
        if s[left] != s[right]:
            return False
        left += 1
        right -= 1
    return True
s = "ANBCDDCBNA"
print(is_palindrome(s))

#time complexity = O(N/2) ~ N
#space complexity = O(1)

#RECUSRION METHOD
def is_string_palidrome(string,L, R):
    if L >= R:
        return True
    if string[L] != string[R]:
        return False
    return is_string_palidrome(string,L+1,R-1)
string = input()
L = 0
R = len(string)-1
print(is_string_palidrome(string,L,R))
#time complexity --> O(N/2) ~ O(N)
#space complexity --> O(N)  <-- space complexity




