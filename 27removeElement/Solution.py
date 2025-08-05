from typing import List

# 問題: Remove Element
# 与えられた配列から特定の値を削除し、削除後の新しい長さを返す問題です。
# 解法: 配列を走査し、特定の値でない要素を前方に移動させます。
# 解法: 最終的に、前方に移動した要素の数を返します。
# 詳しい説明は、LeetCodeの問題ページを参照してください。
# https://leetcode.com/problems/remove-element/
class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        """
        配列 nums から指定した値 val をすべて削除し、残った要素の新しい長さを返す。

        詳細な解説:
        - index: val以外の要素を前方に詰めるためのインデックス。
        - 配列を先頭から走査し、valでない要素を見つけたら、index位置に移動させる。
        - indexを1つ進めることで、次のval以外の要素を詰めていく。
        - ループ終了後、indexが新しい配列の長さとなる。
        - 問題の仕様上、削除された後の要素の並び順は問われない。

        ポイント:
        - in-place（追加の配列を使わず）で処理できる。
        - index未満の部分がval以外の要素で埋まる。
        - index以降の部分はどうなってもよい（LeetCodeの仕様）。
        """
        index = 0
        for i in range(len(nums)):
            if nums[i] != val:
                nums[index] = nums[i]
                index += 1
        return index
    
# 呼び出し例
if __name__ == "__main__":
    # Solutionクラスのインスタンスを作成
    sol = Solution()

    # テストケース
    nums = [3, 2, 2, 3]
    val = 3
    print(sol.removeElement(nums, val))  # 出力: 2
    print(nums[:2])  # 出力: [2, 2] (val以外の要素が前方に詰められた結果)

    # 別のテストケース
    nums2 = [0, 1, 2, 2, 3, 0, 4, 2]
    val2 = 2
    print(sol.removeElement(nums2, val2))