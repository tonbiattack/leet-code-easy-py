# 必要な型をインポートします
from typing import Optional, List

# 二分木のノードを定義するクラス
# 問題概要：
# 二分木の中序 (inorder) 順序でノードの値をリストとして返します。
# 中序順序とは、左部分木 -> 現在のノード -> 右部分木の順でノードを巡回する方法です。
class TreeNode:
    # 初期化メソッド
    def __init__(self, val=0, left=None, right=None):
        """
        val: ノードの値
        left: 左の子ノード (TreeNode または None)
        right: 右の子ノード (TreeNode または None)
        """
        self.val = val
        self.left = left
        self.right = right

# 解法クラス
class Solution:
    # 中序トラバーサルを実行するメソッド
    def inorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        """
        root: 二分木の根ノード (TreeNode または None)
        return: 中序トラバーサルの結果をリストで返す
        """
        # スタックを利用して再帰を模倣する
        st = []  # ノードを一時的に保存するスタック
        res = []  # 結果を保存するリスト

        # 根ノードが存在する間、またはスタックが空でない間、処理を続ける
        while root or st:
            # 左の子ノードをスタックに追加しながら進む
            while root:
                st.append(root)  # 現在のノードをスタックに追加
                root = root.left  # 左の子ノードに移動
            
            # 一番左のノードに到達したら処理を戻す
            root = st.pop()  # スタックから最後のノードを取り出す
            res.append(root.val)  # ノードの値を結果に追加
            
            # 右の子ノードに移動する
            root = root.right

        return res

# 二分木を作成
#       1
#        \
#         2
#        /
#       3
root = TreeNode(1)
root.right = TreeNode(2)
root.right.left = TreeNode(3)

# Solution クラスを使って解を得る
solution = Solution()
result = solution.inorderTraversal(root)  # 中序トラバーサルを実行

# 結果を出力
print(result)  # [1, 3, 2]
