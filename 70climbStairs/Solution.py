class Solution:
    def climbStairs(self, n: int) -> int:
        # n が 1 以下の場合は特別なケース
        # 例えば、n=0 なら階段に上る方法は 0 通り、n=1 なら方法は 1 通り
        if n <= 1:
            return n

        # num1: 前々回の方法数 (初期値は 0)
        # num2: 前回の方法数 (初期値は 1)
        num1, num2 = 0, 1

        # 0 から n-1 回までのループで方法数を更新
        for i in range(n):
            # 次の段の方法数は前回と前々回の和 (フィボナッチ数列に基づく)
            num1, num2 = num2, num1 + num2

        # 最終的に num2 に n 段目の方法数が格納されている
        return num2


if __name__ == "__main__":
    solution = Solution()
    print(solution.climbStairs(3))
