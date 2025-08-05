# LeetCode 28 - Implement strStr()
# 問題: strStr()
# 与えられた文字列 haystack の中から needle を探し、最初に出現する位置を返す問題です。
# 解法: 文字列をスライスしながら needle と一致する部分を探索します。
# 解法: 一致する部分が見つかった場合、そのインデックスを返し、見つからなければ -1 を返します。
# 詳しい説明は、LeetCodeの問題ページを参照してください。
# https://leetcode.com/problems/implement-strstr/
class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        # Step 1: もし haystack が needle より短い場合、必ずマッチしないので -1 を返す。
        if len(haystack) < len(needle):
            return -1

        # Step 2: haystack をスライスしながら needle と一致する部分を探索する。
        # haystack の長さ `len(haystack)` から needle の長さ `len(needle)` を引いた値が探索可能な上限。
        for i in range(len(haystack) - len(needle) + 1):
            # 現在のインデックス i から i + len(needle) の範囲を取得して needle と比較。
            if haystack[i:i+len(needle)] == needle:
                return i  # 一致した場合、インデックス i を返す。

        # Step 3: 一致する部分が見つからなかった場合 -1 を返す。
        return -1


# 呼び出し例
if __name__ == "__main__":
    # Solutionクラスのインスタンスを作成
    sol = Solution()
    print(sol.strStr("absadbutsad", "sad"))  # 出力: 3 (最初の "sad" の位置)
    print(sol.strStr("hello", "ll"))  # 出力: 2 (最初の "ll" の位置)
    print(sol.strStr("aaaaa", "bba"))  # 出力: -1 (一致しない場合)
    print(sol.strStr("", ""))  # 出力: 0 (空文字列の場合)
    print(sol.strStr("abc", "d"))  # 出力: -1 (一致しない場合)
    print(sol.strStr("abc", "a"))  # 出力: 0 (最初の "a" の位置)
