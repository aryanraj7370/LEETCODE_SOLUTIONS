# class Solution:
#     def countPrimes(self, n: int) -> int:
#         if n <=2:
#             return 0

#         count = 0
#         for i in range(2, n):
#             prime  = True

#             for j in range(2,int(i**0.5)+1):
#                 if i % j == 0:
#                     prime = False
#                     break

#             if prime:
#                 count += 1
            
#         return count



class Solution:
    def countPrimes(self, n: int) -> int:
        prime = [True] * n

        if n <= 2:
            return 0

        prime[0] = prime[1] = False

        for i in range(2, int(n**0.5) + 1):
            if prime[i]:
                for j in range(i*i, n, i):
                    prime[j] = False

        return prime.count(True)

        

