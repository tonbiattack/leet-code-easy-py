from typing import List


#問題: Longest Common Prefix
#文字列のリストから最長の共通接頭辞を見つける問題です。
#解法: 文字列のリストを走査し、各文字列の先頭から順に比較していきます。
#共通部分がなくなった時点で、その時点までの文字列を返します。
#解法: 文字列のリストが空の場合は空文字列を返します。
#もしリストが空でない場合、最も短い文字列を基準にして、各文字列の先頭から順に比較します。
#共通部分がなくなった時点で、その時点までの文字列を返します。
class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        """
        文字列リストの中で最長の共通接頭辞を返す。

        Args:
        - strs: 文字列のリスト

        Returns:
        - str: 最長の共通接頭辞。共通接頭辞がない場合は空文字列を返す。
        """
        if not strs:
            return ""

        # 入力リストの中で最も短い文字列を基準とする
        # 文法解説
        # min関数を使用して、最短の文字列を取得
        # key=lenは、文字列の長さを基準に最小値を探すための引数
        shortest_str = min(strs, key=len)

        # 最長共通接頭辞の長さを探す
        for i, char in enumerate(shortest_str):
            # すべての文字列を比較し、共通しているかチェックする
            # 文法解説
            # enumerateを使用して、文字列のインデックスと文字を同時に取得
            # 文字列の各文字が他のすべての文字列で同じかどうかを確認
            for other in strs:
                # 他の文字列のi番目の文字と現在の文字が異なる場合
                # 文法解説
                # if文を使用して、条件を満たすかどうかをチェック
                if other[i] != char:
                    return shortest_str[:i]

        return shortest_str


# 例としての呼び出し
solution = Solution()
strs = ["flower", "flow", "flight"]
result = solution.longestCommonPrefix(strs)
print(f"Longest common prefix: {result}")
