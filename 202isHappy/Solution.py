# 問題の概要
# 与えられた整数 
# 𝑛
# n が「Happy Number」かどうかを判定する問題です。

# 「Happy Number」は以下の操作を繰り返した結果、最終的に 
# 1
# 1 に到達する数のことを指します：
# 数字の各桁の平方の和を計算する。
# 結果を新たな数としてこの操作を繰り返す。
# 繰り返す中で 
# 1
# 1 に到達すれば「Happy」、それ以外の数のループに入れば「Not Happy」。
class Solution:
    def isHappy(self, n: int) -> bool:    
        # すでに訪れた数を記録するセットを用意する
        visit = set()

        # 次の数を計算する補助関数を定義
        def get_next_number(n):
            """
            入力された数 n の各桁の平方の和を計算して返す関数
            """
            output = 0  # 結果を格納する変数を初期化
            while n:
                digit = n % 10  # 数字の最後の桁を取得
                output += digit ** 2  # 桁を2乗して結果に加える
                n = n // 10  # 最後の桁を削除（次の桁に進む）
            return output

        # ハッピー判定のメインループ
        while n not in visit:
            # 現在の数 n を訪問済みとしてセットに追加
            visit.add(n)
            # 次の数を計算
            n = get_next_number(n)
            # 幸せな数（1）に到達した場合は True を返す
            if n == 1:
                return True
        
        # ループに入った場合（以前訪問した数に戻る）には False を返す
        return False


if __name__ == "__main__":
    solution = Solution()
    # 例: 19はハッピーな数
    n = 2
    print(f"Is {n} a Happy Number? {solution.isHappy(n)}")
