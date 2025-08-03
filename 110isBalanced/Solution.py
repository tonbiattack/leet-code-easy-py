# Definition for a binary tree node.
from typing import Optional, List

# 二分木のノードを定義するクラス
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val  # ノードの値
        self.left = left  # 左部分木
        self.right = right  # 右部分木

# 解答クラス
class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        """
        :type root: TreeNode
        :rtype: bool
        """

        # 再帰的にバランスをチェックするヘルパーメソッド
        def check(root):
            # ベースケース: ノードが存在しない場合は高さを0とする
            if root is None:
                return 0

            # 左部分木の高さを再帰的に計算
            left = check(root.left)
            # 右部分木の高さを再帰的に計算
            right = check(root.right)

            # 高さ差が2以上、またはどちらかがアンバランスな場合
            if left == -1 or right == -1 or abs(left - right) > 1:
                return -1  # アンバランスを示すため-1を返す

            # バランスが取れている場合は現在のノードを含む高さを返す
            return 1 + max(left, right)

        # ヘルパー関数の結果が-1でなければバランスが取れている
        return check(root) != -1


# ヘルパー関数: 配列から二分木を構築する
def build_tree_from_list(values: List[Optional[int]]) -> Optional[TreeNode]:
    if not values:  # 空リストの場合はNoneを返す
        return None

    # ルートノードを作成
    root = TreeNode(values[0])
    queue = [root]  # BFS用のキューを初期化
    i = 1  # 配列インデックス

    # キューが空でなく、まだ値が残っている場合
    while queue and i < len(values):
        node = queue.pop(0)  # キューからノードを取得
        if values[i] is not None:  # 値がNoneでない場合
            node.left = TreeNode(values[i])  # 左子ノードを作成
            queue.append(node.left)  # キューに追加
        i += 1
        if i < len(values) and values[i] is not None:  # 次の値が有効なら右子ノードを作成
            node.right = TreeNode(values[i])
            queue.append(node.right)
        i += 1

    return root


# メイン処理部
if __name__ == "__main__":
    # テストケース1: root = [3,9,20,null,null,15,7]
    root1 = build_tree_from_list([3, 9, 20, None, None, 15, 7])
    solution = Solution()
    result1 = solution.isBalanced(root1)
    print(f"Test case 1: {result1}")  # Expected: True

    # テストケース2: root = [1,2,2,3,3,null,null,4,4]
    root2 = build_tree_from_list([1, 2, 2, 3, 3, None, None, 4, 4])
    result2 = solution.isBalanced(root2)
    print(f"Test case 2: {result2}")  # Expected: False

    # テストケース3: root = []
    root3 = build_tree_from_list([])
    result3 = solution.isBalanced(root3)
    print(f"Test case 3: {result3}")  # Expected: True
