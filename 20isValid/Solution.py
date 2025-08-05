# 問題: Valid Parentheses
# 与えられた文字列が有効な括弧の組み合わせであるかを判定する問題です。
# 有効な括弧の組み合わせとは、すべての開き括弧に対して対応する閉じ括弧が存在し、
# その順序も正しいものを指します。
# 解法: スタックを使用して、開き括弧を管理し、閉じ括弧が出現した際に対応する開き括弧がスタックのトップにあるかを確認します。
class Solution:
    def isValid(self, s: str) -> bool:
        # スタックの初期化
        stack = []

        # 閉じ括弧と対応する開き括弧のマッピングを定義
        closeToOpen = {")": "(", "]": "[", "}": "{"}

        # 文字列を1文字ずつ処理
        for c in s:
            # 文字が閉じ括弧である場合
            if c in closeToOpen:
                # スタックが空でないかつスタックのトップが対応する開き括弧であれば、スタックから取り出す
                if stack and stack[-1] == closeToOpen[c]:
                    stack.pop()
                # 対応する開き括弧でない場合、文字列は不正
                else:
                    return False
            # 文字が開き括弧である場合、スタックに追加
            else:
                stack.append(c)

        # スタックが空なら全ての括弧が対応しているためTrueを返す
        return True if not stack else False


# Solutionクラスのインスタンスを作成
sol = Solution()

# テストケースを定義
print(sol.isValid("[]"))        # 出力: True
# print(sol.isValid("([{}])"))    # 出力: True
print(sol.isValid("[(])"))      # 出力: False
print(sol.isValid("{[()]}"))    # 出力: True
print(sol.isValid("{[(])}"))    # 出力: False
