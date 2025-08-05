from typing import List

# 問題: Remove Duplicates from Sorted Array
# ソートされた配列から重複を取り除き、新しい長さを返す問題です。
# 解法: setを使用して重複を取り除き、ソートされた状態を保ちます。
# 解法: 元のリストを直接上書きすることで、メモリ効率を良くします。
# 詳しい説明は、LeetCodeの問題ページを参照してください。
# https://leetcode.com/problems/remove-duplicates-from-sorted-array/
class Solution:
    # removeDuplicatesメソッドはソート済みのリストから重複を取り除き、新しい長さを返します。
    def removeDuplicates(self, nums: List[int]) -> int:
        # 重複を取り除くためにsetを使用します。
        # set(nums)はnumsのすべての要素を一意にします（順序は保持されません）。
        # sorted(set(nums))は一意にした後、昇順にソートします。
        nums[:] = sorted(set(nums))  # nums[:]は元のリストを直接上書きする書き方です。
        # 重複を取り除いたリストの長さを返します。
        return len(nums)

# テストコードの作成
if __name__ == "__main__":
    # Solutionクラスのインスタンスを作成します。
    solution = Solution()

    # テスト対象のリストを定義します。入力はソートされたリストが前提です。
    nums = [0, 0, 1, 1, 1, 2, 2, 3, 3, 4]

    # removeDuplicatesメソッドを呼び出して、重複を除去したリストの長さを取得します。
    new_length = solution.removeDuplicates(nums)

    # 結果を出力します。
    # 重複を取り除いた新しいリストの長さ。
    print("New length:", new_length)
    # 重複を取り除いたリスト（先頭new_length分のみ）。
    print("Modified array:", nums[:new_length])
