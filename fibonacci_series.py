class solution:
    def function(self,num):
        if num == 0 or num == 1:
            return num
        return self.function(num-1) + self.function(num-2)

    def fibo(self, n:int):
        answer = self.function(n)
        return answer

# time complexity --> O(2**n)
# space complexity --> O(2**n)

