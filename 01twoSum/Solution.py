from typing import List

# 問題: Two Sum
# リスト内の2つの数値の和がターゲットと等しくなるインデックスを返す
# 解説: この問題は、ハッシュマップを使用して効率的に解決できます。
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        numMap = {}
        n = len(nums)

        for i in range(n):
            complement = target - nums[i]
            if complement in numMap:
                return [numMap[complement], i]
            numMap[nums[i]] = i

        return []  # No solution found

# 呼び出し箇所
sol = Solution()
print(sol.twoSum([2, 7, 11, 15], 9))  # 出力: [0, 1]