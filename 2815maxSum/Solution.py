# 必要なライブラリをインポートします。
# defaultdict: キーが存在しない場合にデフォルト値を設定できる辞書型
# List: 型ヒントとしてリストを指定するためのモジュール
from collections import defaultdict
from typing import List

# ソリューションクラスを定義します。
class Solution:
    # 最大ペアの合計を計算する関数
    def maxSum(self, nums: List[int]) -> int:
        """
        与えられた配列 nums に対して、最も大きな共通の最大桁を持つ数字のペアを見つけ、
        その合計を返します。ペアが見つからない場合は -1 を返します。
        """
        # 最大桁ごとの最大値を保持する辞書。デフォルト値は0。
        max_by_digit = defaultdict(int)
        # 最大ペアの合計を格納する変数。初期値はペアが存在しないことを示す -1。
        max_sum = -1

        # 配列の各数値をループ処理します。
        for num in nums:
            # 数値を文字列に変換して最大桁を取得します。
            digit = max(str(num))  # 数字を文字列化してその中の最大値を取得

            # すでに同じ最大桁を持つ数字が記録されている場合
            if digit in max_by_digit:
                # 既存の最大値と現在の数字の合計を比較し、最大ペアの合計を更新します。
                max_sum = max(max_sum, max_by_digit[digit] + num)

            # 現在の数字をその桁の最大値として更新します。
            max_by_digit[digit] = max(max_by_digit[digit], num)

        # 最終的な最大ペアの合計を返します。
        return max_sum


# 呼び出し箇所の作成
if __name__ == "__main__":
    # Solution クラスのインスタンスを作成
    solution = Solution()

    # 入力例を定義
    example_input = [51, 71, 17, 42]

    # maxSum 関数を呼び出して結果を取得
    result = solution.maxSum(example_input)

    # 結果を出力
    print(f"Input: {example_input}")
    print(f"Output: {result}")

# 解説:
# 入力例 [51, 71, 17, 42] についての詳細な流れ
# 数値: 51 -> 最大桁: 5
# 数値: 71 -> 最大桁: 7
# 数値: 17 -> 最大桁: 7 （同じ桁を持つ71とペア。ペア合計: 71 + 17 = 88）
# 数値: 42 -> 最大桁: 4
# 最大ペアの合計は 88。結果として出力されます。
