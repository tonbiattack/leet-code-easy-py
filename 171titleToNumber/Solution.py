class Solution:
    def titleToNumber(self, columnTitle: str) -> int:
        # 初期値を定義
        # `ans` は最終的な結果を格納する変数
        # `pos` は桁の位置を示す (0ベースで計算)
        ans, pos = 0, 0
        
        # 入力された文字列を逆順にして処理する
        # 例: "ZY" -> ['Y', 'Z']
        for letter in reversed(columnTitle):
            # ord(letter) - 64: 'A' が 1, 'B' が 2 となる値を取得する
            # 'A' のASCIIコードは65であり、64を引くことで 'A' を1にする
            digit = ord(letter) - 64
            
            # 26の累乗を掛けることでExcelの列番号形式を再現する
            # 例: 'B' -> 2 * (26^0), 'A' -> 1 * (26^1)
            ans += digit * (26 ** pos)
            
            # 次の桁に進むので `pos` をインクリメント
            pos += 1
        
        # 最終結果を返す
        return ans

# 呼び出し例
solution = Solution()

# テストケース
print(solution.titleToNumber("A"))  # 出力: 1
print(solution.titleToNumber("AB")) # 出力: 28
print(solution.titleToNumber("ZY")) # 出力: 701
