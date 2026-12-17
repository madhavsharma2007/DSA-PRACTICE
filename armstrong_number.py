n = int(input())
num = n 
result = 0

count = 0
while num > 0:
    count += 1
    lastdigit = num % 10
    num //= 10

num = n
while num > 0:
    last_digit = num % 10
    result += last_digit ** count
    num //= 10

if n == result:
    print("Armstrong", result)
else:
    print("Not Armstrong", result)


# time complexity = O(log10 (N))
# space complxity = o(1)
