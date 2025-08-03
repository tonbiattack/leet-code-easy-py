from typing import List


class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        ans = 0
        for n in nums:
            ans ^= n
        return ans

# 呼び出し箇所の例
solution = Solution()
print(solution.singleNumber([2,2,1]))