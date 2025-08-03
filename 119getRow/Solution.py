from typing import List

# Solutionクラスの定義
class Solution:
    # パスカルの三角形の指定された行を取得する関数
    def getRow(self, rowIndex: int) -> List[int]:
        # res にパスカルの三角形の全行を格納する。初期値として最初の行 [1] を設定
        res = [[1]]

        # 0からrowIndex-1まで繰り返し計算を行い、rowIndex行目を求める
        for i in range(rowIndex):
            # 現在の最後の行（res[-1]）の前後に0を追加した新しいリストtempを作成
            # 例: 現在の行が [1, 2, 1] の場合、temp は [0, 1, 2, 1, 0]
            temp = [0] + res[-1] + [0]
            row = []  # 現在の行を格納するリスト

            # 現在の行を構成するループ
            # temp内の隣接する要素の和を計算し、新しい行の各要素を作成
            for j in range(len(res[-1]) + 1):
                # row.append(temp[j] + temp[j + 1]) により、新しい行の要素を追加
                row.append(temp[j] + temp[j + 1])

            # 完成した行を res に追加
            res.append(row)

        # 最後に、res の最後の行を返す
        # この時点で res[-1] は指定された rowIndex 行目となる
        return res[-1]

# Solution クラスのインスタンスを作成
solution = Solution()

# rowIndex = 3（4行目、0始まり）を取得
result = solution.getRow(3)

# 結果を出力
print(result)  # 出力: [1, 3, 3, 1]
