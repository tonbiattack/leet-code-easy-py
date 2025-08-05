#問題: Roman to Integer
#ローマ数字を整数に変換する問題です。
#ローマ数字は特定の規則に従って表現され、特定の文字の組み合わせで整数を表します。
#詳しい説明は、LeetCodeの問題ページを参照してください。
#https://leetcode.com/problems/roman-to-integer/
#解法: 各ローマ数字の値を辞書で管理し、文字列を一文字ずつ処理して整数値に変換します。
class Solution:
    def romanToInt(self, s: str) -> int:
        # ローマ数字とその対応する整数値を保持する辞書
        m = {
            'I': 1,
            'V': 5,
            'X': 10,
            'L': 50,
            'C': 100,
            'D': 500,
            'M': 1000
        }
        
        ans = 0  # 結果の初期値を0に設定
        
        # 文字列sを一文字ずつ処理
        for i in range(len(s)):
            # 特定の条件下で減算が必要かどうかをチェック
            # iが最後の文字でなく、かつ現在のローマ数字が次のローマ数字よりも小さい場合
            if i < len(s) - 1 and m[s[i]] < m[s[i+1]]:
                ans -= m[s[i]]  # 減算
            else:
                ans += m[s[i]]  # 加算
        
        return ans

# 呼び出し箇所
if __name__ == "__main__":
    # Solutionクラスのインスタンスを作成
    sol = Solution()

    # ローマ数字を整数に変換する例
    roman_str = "MCMXCIV"  # 例: 1994に相当するローマ数字
    result = sol.romanToInt(roman_str)

    # 結果の出力
    print(f"The integer value of the Roman numeral {roman_str} is: {result}")
