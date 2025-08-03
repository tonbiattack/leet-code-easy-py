# 問題の概要
# 単方向リンクリストが与えられます。そのリンクリストが回文（前から読んでも後ろから読んでも同じ）であるかどうかを判定する関数を実装します。

# アプローチ
# 前半部分をスタックに格納:

# スタックを利用して、リストの前半部分を保存します。
# 2つのポインタ（fastとslow）を使ってリストをトラバースし、fastがリストの終わりに到達する間に、slowを進めて中間地点を見つけます。
# 中央のノードをスキップ:

# ノード数が奇数の場合、fastが最後のノードに止まるため、この場合にslowを1つ進めます（中央のノードをスキップします）。
# 後半部分と比較:

# slowから後半部分をトラバースし、スタックに保存された値（前半部分）と比較します。
# 比較中に不一致が見つかれば、回文ではありません。
# 結果を返す:

# 全ての値が一致すれば回文です。

# ListNodeクラスの定義
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val  # ノードの値
        self.next = next  # 次のノードへの参照

# Solutionクラスの定義
class Solution:
    def isPalindrome(self, head: ListNode) -> bool:
        """
        リンクリストが回文かを判定する関数。
        :param head: リストの先頭ノード
        :return: 回文ならTrue、そうでなければFalse
        """
        # スタックを使用するための初期化
        fast = slow = head
        stack = []

        # リンクリストの前半部分をスタックに追加
        while fast and fast.next:
            stack.append(slow.val)  # slowの現在の値をスタックに追加
            slow = slow.next  # slowを次に進める
            fast = fast.next.next  # fastは2つ進む

        # 奇数個のノードがある場合、中央のノードをスキップ
        if fast:
            slow = slow.next

        # 後半部分のノードとスタックの値を比較
        while slow:
            if stack.pop() != slow.val:  # スタックの最後の値と現在のslowの値を比較
                return False  # 一致しない場合、回文ではない
            slow = slow.next  # slowを次に進める

        return True  # すべての値が一致した場合、回文である

# 呼び出し箇所
def create_linked_list(values):
    """
    配列からリンクリストを作成する関数。
    :param values: リンクリストに変換する値のリスト
    :return: リストの先頭ノード
    """
    if not values:  # 空のリストの場合、Noneを返す
        return None
    head = ListNode(values[0])  # 先頭ノードを作成
    current = head
    for value in values[1:]:
        current.next = ListNode(value)  # 新しいノードを作成してリンクする
        current = current.next  # currentを次のノードに進める
    return head

# リンクリストを作成
values = [1, 2, 2, 1]  # 回文となる配列
head = create_linked_list(values)

# Solutionクラスを呼び出して判定
solution = Solution()
result = solution.isPalindrome(head)
print(result)  # 出力: True
