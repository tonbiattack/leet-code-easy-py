class Solution:
    def isPalindrome(self, x: int) -> bool:
        if x < 0:
            return False
        
        return str(x) == str(x)[::-1]

# 呼び出し箇所
sol = Solution()
print(sol.isPalindrome(121))  # 出力: True
print(sol.isPalindrome(-121))  # 出力: False