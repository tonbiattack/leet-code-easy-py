from typing import List

# 問題の概要：
# 与えられたソートされた整数のリスト nums に対して、連続する整数の範囲を文字列形式でまとめたリストを返す関数 summaryRanges を作成します。
class Solution:
    def summaryRanges(self, nums: List[int]) -> List[str]:
        ranges = []  # 各範囲を[start, end]形式で記録するリスト
        
        # 数字を順に処理
        for n in nums:
            # 既に範囲が存在し、かつ現在の数字が最後の範囲の終わり+1である場合
            if ranges and ranges[-1][1] == n - 1:
                ranges[-1][1] = n  # 最後の範囲の終了値を更新
            else:
                ranges.append([n, n])  # 新しい範囲を開始
        
        # 範囲を文字列に変換
        return [
            f'{x}->{y}' if x != y else f'{x}'  # x == y の場合は単一値として出力
            for x, y in ranges
        ]

if __name__ == "__main__":
    solution = Solution()
    
    # テストケース1
    nums = [0, 1, 2, 4, 5, 7]
    print(solution.summaryRanges(nums))  # 出力: ["0->2", "4->5", "7"]
    
    # テストケース2
    nums = [0, 2, 3, 4, 6, 8, 9]
    print(solution.summaryRanges(nums))  # 出力: ["0", "2->4", "6", "8->9"]
    
    # テストケース3
    nums = []
    print(solution.summaryRanges(nums))  # 出力: []
    
    # テストケース4
    nums = [-1]
    print(solution.summaryRanges(nums))  # 出力: ["-1"]
    
    # テストケース5
    nums = [0, 1, 2, 3, 4, 5]
    print(solution.summaryRanges(nums))  # 出力: ["0->5"]
