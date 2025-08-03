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




sol = Solution()
sol.strStr("absadbutsad", "sad")
