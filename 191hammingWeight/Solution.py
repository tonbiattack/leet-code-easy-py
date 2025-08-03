# クラス定義
# LeetCodeではSolutionというクラス名を使う仕様になっています。
# 問題概要
# 与えられた非負整数 
# 𝑛
# n の2進数表記で 1 がいくつあるかを計算する問題です。この「1」の数を「ハミングウェイト」と呼びます。
class Solution:
    # hammingWeightメソッドの定義
    # 引数: 整数 n（2進数表記で扱います）
    # 戻り値: n の 2 進数表記における '1' の個数（整数型）
    def hammingWeight(self, n: int) -> int:
        # カウント変数を初期化。これは '1' の数を記録します。
        count = 0

        # n が 0 になるまで繰り返します。
        while n != 0:
            # AND 演算 (n & (n - 1)) を行います。
            # この操作で、n の最下位の '1' が 0 に変わります。
            n &= (n - 1)

            # '1' をカウントアップします。
            count += 1

        # すべての '1' をカウントし終えたら結果を返します。
        return count


# Solutionクラスのインスタンスを作成
solution = Solution()

# テストケース
n = 0b00000000000000000000000000001011  # 入力は2進数表記で '1011' の場合を示す
result = solution.hammingWeight(n)

# 結果を出力
print(f"入力 {bin(n)} のハミングウェイトは: {result} 個です")
