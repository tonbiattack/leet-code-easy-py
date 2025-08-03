from typing import List


class Solution:
    def generate(self, numRows: int) -> List[List[int]]:
        # numRows が 0 の場合は空リストを返す
        if numRows == 0:
            return []  # Pascal's Triangle の行数が 0 の場合は三角形が存在しない

        # numRows が 1 の場合は最初の行のみを返す
        if numRows == 1:
            return [[1]]  # Pascal's Triangle の最初の行は常に [1]

        # 再帰的に numRows - 1 行を計算して取得
        prev_rows = self.generate(numRows - 1)  
        # prev_rows は今まで生成されたすべての行を保持するリスト

        # 直前の行を取得（前の行の最後の行）
        prev_row = prev_rows[-1]

        # 現在の行の初期化（最初の要素は常に 1）
        current_row = [1]

        # 現在の行の中間要素を計算
        for i in range(1, numRows - 1):  # インデックス 1 から numRows - 2 まで
            current_row.append(prev_row[i - 1] + prev_row[i])
            # 上の行の要素を足し合わせて現在の行の要素を計算

        # 現在の行の最後の要素を追加（常に 1）
        current_row.append(1)

        # 現在の行をこれまでの結果に追加
        prev_rows.append(current_row)

        # 全ての行を返す
        return prev_rows

# ソリューションインスタンスを作成
solution = Solution()

# 生成したい行数を指定して関数を呼び出す
numRows = 5
result = solution.generate(numRows)

# 結果を出力
print("Pascal's Triangle for", numRows, "rows:")
for row in result:
    print(row)
