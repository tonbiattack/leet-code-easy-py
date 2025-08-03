from collections import deque

# クラス MyStack を定義。キューを内部で利用してスタックの動作を再現する。
class MyStack:

    # 初期化メソッド。dequeを用いてキューを作成する。
    def __init__(self):
        self.q = deque()  # dequeはPython標準ライブラリの両端キュー（double-ended queue）

    # push メソッド
    # 要素 x をスタックに追加する。
    def push(self, x: int) -> None:
        self.q.append(x)  # dequeの右端に要素を追加
        # 新しい要素をキューの最前面に移動するためにループを実行
        for _ in range(len(self.q) - 1):
            # deque.popleft() でキューの先頭を削除し、それを再び右端に追加
            self.q.append(self.q.popleft())

    # pop メソッド
    # スタックの最上位（キューの先頭）を削除して返す。
    def pop(self) -> int:
        return self.q.popleft()  # dequeの先頭要素を削除して返す

    # top メソッド
    # スタックの最上位（キューの先頭）を取得する。
    def top(self) -> int:
        return self.q[0]  # dequeの最前面の要素を取得（削除はしない）

    # empty メソッド
    # スタックが空かどうかを判定する。
    def empty(self) -> bool:
        return len(self.q) == 0  # dequeが空ならTrueを返す

# MyStack クラスのインスタンスを作成
stack = MyStack()

# スタックに要素を追加
stack.push(1)  # スタック: [1]
stack.push(2)  # スタック: [2, 1]
stack.push(3)  # スタック: [3, 2, 1]

# 最上位の要素を取得
print(stack.top())  # 出力: 3

# 最上位の要素を削除して取得
print(stack.pop())  # 出力: 3

# スタックが空かどうかを確認
print(stack.empty())  # 出力: False

# 残りの要素を削除
print(stack.pop())  # 出力: 2
print(stack.pop())  # 出力: 1

# 再度、空かどうかを確認
print(stack.empty())  # 出力: True
