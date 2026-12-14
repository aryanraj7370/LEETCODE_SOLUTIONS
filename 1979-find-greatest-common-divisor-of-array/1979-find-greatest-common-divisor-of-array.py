class Solution:
    def findGCD(self, nums: list[int]) -> int:
        a, b = min(nums), max(nums)
        
        # Euclidean algorithm
        while b:
            a, b = b, a % b
            
        return a