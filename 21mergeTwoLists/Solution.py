# Definition for singly-linked list.
from typing import Optional

# 問題: Merge Two Sorted Lists
# 2つのソートされた連結リストをマージして、新しいソートされた連結リストを作成する問題です。
# 解法: 2つのリストを比較しながら、値の小さい方を新しいリストに追加していきます。
# 解法: 新しいリストの先頭にダミーノードを使用し、最後にダミーノードの次のノードを返します。


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

# 解法: 2つのリストを比較しながら、値の小さい方を新しいリストに追加していきます。
# 解法: 新しいリストの先頭にダミーノードを使用し、最後にダミーノードの次のノードを返します。
# 詳しい説明は、LeetCodeの問題ページを参照してください。
# https://leetcode.com/problems/merge-two-sorted-lists/


# 詳細なロジックの説明:
# 1. ダミーノードを作成し、現在のノードを指すポインタを初期化します。
# 2. 2つのリストの先頭から比較を始めます。
# 3. どちらかのリストが空になるまで、値を比較し、小さい方のノードを新しいリストに追加します。
# 4. どちらかのリストが空になった場合、残りのノードを新しいリストに追加します。
# 5. ダミーノードの次のノードを返して、新しいソートされた連結リストを完成させます。
class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        """
        2つのソート済み連結リスト list1, list2 を昇順でマージし、新しい連結リストを返す。

        詳細な解説:
        - まず、ダミーノード(dummy)を作成し、cur(現在のノード)をdummyに設定する。
        - 2つのリストの先頭ノードを比較し、値が小さい方をcur.nextに繋げる。
        - curと選択したノード(list1またはlist2)を次に進める。
        - どちらかのリストが空になるまでこの操作を繰り返す。
        - 片方のリストが残った場合は、そのままcur.nextに繋げる。
        - 最後に、dummy.next(ダミーノードの次)を返すことで、マージされた新しいリストの先頭を返す。

        ポイント:
        - ダミーノードを使うことで、先頭の処理を簡単にし、特別な場合分けを減らせる。
        - ループ内でcurを進めることで、常に新しいリストの末尾にノードを追加できる。
        - どちらかのリストが空になったら、残りをそのまま繋げるだけでよい。
        """
        cur = dummy = ListNode()
        while list1 and list2:
            if list1.val < list2.val:
                cur.next = list1
                list1, cur = list1.next, list1
            else:
                cur.next = list2
                list2, cur = list2.next, list2

        # どちらかのリストが残っていれば、そのまま繋げる
        if list1 or list2:
            cur.next = list1 if list1 else list2

        # ダミーノードの次のノードがマージ結果の先頭
        return dummy.next

# 呼び出し例
if __name__ == "__main__":
    # 連結リストの作成
    list1 = ListNode(1, ListNode(2, ListNode(4)))
    list2 = ListNode(1, ListNode(3, ListNode(4)))

    # Solutionクラスのインスタンスを作成
    sol = Solution()

    # 2つの連結リストをマージ
    merged_list = sol.mergeTwoLists(list1, list2)

    # マージ結果の出力
    while merged_list:
        print(merged_list.val, end=" -> ")
        merged_list = merged_list.next
    print("None")
# 出力例: 1 -> 1 -> 2 -> 3 -> 4 -> 4 -> None