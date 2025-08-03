from typing import Optional


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

# 問題の概要
# 2つの単方向リンクリストが与えられ、それらが交わるノード（交差点）を見つける問題です。交差するとは、リストのノードが共有されることを意味します。
class Solution:
    def getIntersectionNode(self, headA: ListNode, headB: ListNode) -> Optional[ListNode]:
        # 2つのスタックを用意して、それぞれのリストのノードを格納する。
        stackA = []  # リストA用のスタック
        stackB = []  # リストB用のスタック

        # リストAのノードを順番にスタックに格納
        while headA:
            stackA.append(headA)
            headA = headA.next  # 次のノードに移動

        # リストBのノードを順番にスタックに格納
        while headB:
            stackB.append(headB)
            headB = headB.next  # 次のノードに移動

        # 交差ノードを追跡するための変数
        prev = None

        # スタックを後ろから取り出し、ノードが同じか確認
        while stackA and stackB:
            nodeA = stackA.pop()  # リストAの最後のノードを取り出す
            nodeB = stackB.pop()  # リストBの最後のノードを取り出す

            # ノードが異なれば交差点は直前のノード
            if nodeA != nodeB:
                return prev

            # ノードが一致する場合、それが交差ノードの可能性あり
            prev = nodeA

        # 交差ノードがない場合、Noneを返す
        return prev

# リストAとリストBを作成
# 例: リストA: 1 -> 2 -> 3 -> 4 -> 5
#      リストB: 6 -> 4 -> 5
node1 = ListNode(1)
node2 = ListNode(2)
node3 = ListNode(3)
node4 = ListNode(4)
node5 = ListNode(5)

node6 = ListNode(6)

# リストAの構築
node1.next = node2
node2.next = node3
node3.next = node4
node4.next = node5

# リストBの構築（交差する部分を作成）
node6.next = node4

# 関数を呼び出し、結果を取得
solution = Solution()
intersection = solution.getIntersectionNode(node1, node6)

# 結果を表示
if intersection:
    print(f"交差ノードの値: {intersection.val}")
else:
    print("交差ノードはありません")
