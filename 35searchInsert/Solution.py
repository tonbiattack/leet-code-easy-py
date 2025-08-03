from typing import List

class Solution:
    def searchInsert(self, nums: List[int], target: int) -> int:
        left = 0
        right = len(nums) - 1

        # 二分探索を実施
        while left <= right:
            # mid をループ内で更新する必要がある
            mid = (left + right) // 2

            if target > nums[mid]:
                left = mid + 1
            elif nums[mid] > target:
                right = mid - 1
            else:
                return mid  # target と一致するインデックスを返す

        # target が存在しない場合、挿入位置のインデックスを返す
        return left

# インスタンス作成
sol = Solution()

# テストケース
print(sol.searchInsert([1, 3, 5, 6], 5))  # 出力: 2
print(sol.searchInsert([1, 3, 5, 6], 2))  # 出力: 1
print(sol.searchInsert([1, 3, 5, 6], 7))  # 出力: 4
print(sol.searchInsert([1, 3, 5, 6], 0))  # 出力: 0
