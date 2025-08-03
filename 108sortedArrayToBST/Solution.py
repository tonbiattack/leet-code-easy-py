
# TreeNodeクラスの定義
from typing import Optional, List


class TreeNode:
    """
    二分探索木のノードを表すクラス。

    Attributes:
        val (int): ノードの値
        left (Optional[TreeNode]): 左の子ノード（存在しない場合はNone）
        right (Optional[TreeNode]): 右の子ノード（存在しない場合はNone）
    """

    def __init__(self, x: int):
        """
        TreeNodeの初期化。

        Args:
            x (int): ノードに格納する値
        """
        self.val = x  # ノードの値
        self.left: Optional[TreeNode] = None  # 左の子ノードへの参照
        self.right: Optional[TreeNode] = None  # 右の子ノードへの参照


class Solution:
    def sortedArrayToBST(self, nums: List[int]) -> Optional[TreeNode]:
        # ベース条件: 入力リストが空の場合、終了条件としてNoneを返します。
        if len(nums) == 0:
            return None

        # 中央のインデックスを計算します。これが二分探索木の現在のルートノードになります。
        mid = len(nums)//2

        # 中央の値を持つTreeNodeを作成します。このノードが現在の部分木のルートになります。
        root = TreeNode(nums[mid])

        # 左部分配列を再帰的に処理して左部分木を作成します。
        root.left = self.sortedArrayToBST(nums[:mid])

        # 右部分配列を再帰的に処理して右部分木を作成します。
        root.right = self.sortedArrayToBST(nums[mid+1:])

        # ルートノードを返します。このルートノードは最終的に全体の木のルートになります。
        return root


# 入力リスト（ソート済み）
nums = [-10, -3, 0, 5, 9]

# Solutionインスタンスの作成
solution = Solution()

# 関数を呼び出し、結果の二分探索木のルートノードを取得
result_tree = solution.sortedArrayToBST(nums)

# 結果の二分探索木を表示するためのユーティリティ関数


def print_tree(node, level=0, side="root"):
    if node is not None:
        print("    " * level + f"{side}: {node.val}")
        print_tree(node.left, level + 1, "L")
        print_tree(node.right, level + 1, "R")


# 結果を出力
print_tree(result_tree)
