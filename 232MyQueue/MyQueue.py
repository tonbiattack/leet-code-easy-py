# クラス MyQueue を定義
class MyQueue(object):
    def __init__(self):
        """
        初期化メソッド
        キューを実現するために2つのスタックを使用します。
        - in_stk: 新しい要素を入れるためのスタック
        - out_stk: 要素を取り出すためのスタック
        """
        self.in_stk = []  # 入力用スタック
        self.out_stk = []  # 出力用スタック

    def push(self, x):
        """
        要素をキューの末尾に追加します。
        - 引数:
          - x: キューに追加する値
        """
        # 入力スタックに要素を追加
        self.in_stk.append(x)

    def pop(self):
        """
        キューの先頭から要素を削除し、その値を返します。
        - 戻り値:
          - 削除された先頭の要素
        """
        # 必要に応じてスタックを切り替える
        self.peek()
        # out_stk からポップして先頭要素を返す
        return self.out_stk.pop()

    def peek(self):
        """
        キューの先頭要素を取得しますが、削除はしません。
        - 戻り値:
          - キューの先頭要素
        """
        # out_stk が空の場合、in_stk の全要素を out_stk に移動
        if not self.out_stk:
            while self.in_stk:
                self.out_stk.append(self.in_stk.pop())
        # out_stk の最後の要素がキューの先頭を表す
        return self.out_stk[-1]

    def empty(self):
        """
        キューが空であるかを判定します。
        - 戻り値:
          - True: キューが空
          - False: キューに要素が存在する
        """
        # 両方のスタックが空であればキューも空
        return not self.in_stk and not self.out_stk
