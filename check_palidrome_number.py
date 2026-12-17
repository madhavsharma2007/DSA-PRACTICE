n = int(input())
num = n
result = 0

while num > 0:
    last_digit = num % 10
    result = result * 10 + last_digit
    num //= 10
print(f"Result = {result}")

if n == result:
    print("Palidrome Number")
else:
    print("Not Palidrome")


# time complexity = O(log10 (N))
# space complexity = O(1)