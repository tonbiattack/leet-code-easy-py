class Solution:
    def isPowerOfTwo(self, n: int) -> bool:
        # もし n が 0 以下であれば、2 の累乗数ではないので False を返す
        if n <= 0:
            return False
        
        # Python の整数は無限精度だが、この問題では 32-bit 整数を仮定する
        # 最大の 2 の累乗数は 2^30 (1073741824) なので範囲内でループを行う
        for i in range(31):  # 0 から 30 までの指数を試す
            ans = 2 ** i     # 2 を i 乗した結果を計算
            if ans == n:     # もし計算結果が n と一致したら True を返す
                return True
        
        # 全ての指数を試しても一致しなければ False を返す
        return False

# Solution クラスのインスタンスを作成
sol = Solution()

# テストケースを実行
print(sol.isPowerOfTwo(6))  # 出力: False (6 は 2 の累乗数ではない)
