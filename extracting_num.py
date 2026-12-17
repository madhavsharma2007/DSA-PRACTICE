n = int(input())
num = n
count = 0
while num > 0:
    count += 1
    last_num = num % 10
    num = num // 10  # //10 this removes the decimal value
print(f"total number of digit in the number : {count}")

# time complexity = O(log 10)