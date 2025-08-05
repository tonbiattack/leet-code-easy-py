#問題: Palindrome Number
#整数が回文数かどうかを判定する問題です。
#回文数とは、前から読んでも後ろから読んでも同じ数のことです。
#負の整数は回文数ではありません。
#解法: 整数を文字列に変換し、逆順にして比較することで判定できます。
class Solution:
    def isPalindrome(self, x: int) -> bool:
        if x < 0:
            return False
        
        return str(x) == str(x)[::-1]

# 呼び出し箇所
sol = Solution()
print(sol.isPalindrome(121))  # 出力: True
print(sol.isPalindrome(-121))  # 出力: False