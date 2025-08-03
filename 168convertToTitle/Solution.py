class Solution(object):
    def convertToTitle(self, columnNumber):
        # 結果を保持する空の文字列を用意します
        output = ""
        # columnNumberが正の間、ループを続けます
        while columnNumber > 0:
            # Excelの列番号は1から始まるため、0ベースの計算に合わせて1を引きます
            # 現在の文字を計算するために26で割った余りを使用します
            current_char = chr(ord('A') + (columnNumber - 1) % 26)
            # 計算した文字を結果の先頭に追加します
            output = current_char + output
            # columnNumberを26で割り、その商を次の計算に使用します
            columnNumber = (columnNumber - 1) // 26
        # 結果の文字列を返します
        return output

if __name__ == "__main__":
    # Solutionクラスのインスタンスを作成します
    solution = Solution()
    # テストケースを定義します
    test_cases = [1, 28, 701, 2147483647]
    # 各テストケースで関数を呼び出して結果を表示します
    for case in test_cases:
        print(f"Column number: {case}, Column title: {solution.convertToTitle(case)}")
