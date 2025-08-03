# Definition for a binary tree node.
from typing import Optional


class TreeNode:
    # TreeNodeクラスのコンストラクタ
    # val: ノードの値（デフォルト0）
    # left: 左の子ノード（デフォルトNone）
    # right: 右の子ノード（デフォルトNone）
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def isSymmetric(self, root: Optional[TreeNode]) -> bool:
        # 二分木が左右対称であるかを判定するメインメソッド

        def is_mirror(n1, n2):  # ヘルパーメソッド: n1 と n2 が鏡像かどうかをチェック
            if not n1 and not n2:
                # 両方が None の場合、鏡像である（対称なので True）
                return True

            if not n1 or not n2:
                # どちらか一方のみが None の場合、鏡像ではない（対称でないので False）
                return False

            # 現在のノードの値が一致し、
            # n1 の左部分木と n2 の右部分木が対称であり、
            # n1 の右部分木と n2 の左部分木が対称である場合のみ、鏡像と判定
            return (
                n1.val == n2.val and               # 現在のノードの値が一致する
                is_mirror(n1.left, n2.right) and   # n1 の左部分木と n2 の右部分木が対称である
                is_mirror(n1.right, n2.left)       # n1 の右部分木と n2 の左部分木が対称である
            )

        # 根ノードの左右部分木が鏡像であるかを判定する
        return is_mirror(root.left, root.right)



# ノードを生成してツリー構造を作成
p = TreeNode(1)
p.left = TreeNode(2)
p.right = TreeNode(2)
p.left.left = TreeNode(3)
p.left.right = TreeNode(4)
p.right.right = TreeNode(3)
p.right.left = TreeNode(4)


# Solutionインスタンスを生成して、countNodesを呼び出し
solution = Solution()
print(solution.isSymmetric(p))  # 結果は7が出力されるはずです
