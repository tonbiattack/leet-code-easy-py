from typing import List, Optional


class Solution:
    def postorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        # headは現在処理中のノードを指すポインタとして使います
        head = root
        
        # スタック: 右の子ノードを記録しておくために使います
        stack = []
        
        # 結果を格納するリスト
        res = []

        # headがNoneではない、もしくはスタックが空でない限りループ
        while head or stack:
            if head:
                # 現在のノードの値を結果リストに追加します
                res.append(head.val)
                
                # 左の子ノードが存在する場合、右の子ノードをスタックに記録しておきます
                if head.left:
                    stack.append(head.left)
                
                # 次に右の子ノードに移動します
                head = head.right
            else:
                # スタックが空でない場合、次に左側のノードを処理します
                head = stack.pop()

        # 現時点でリストには逆順に格納されているので、これを反転して後順走査の順序に直します
        res.reverse()
        return res

# TreeNodeクラスの定義
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

# 二分木の作成
#       1
#      / \
#     2   3
#    / \
#   4   5
root = TreeNode(1)
root.left = TreeNode(2)
root.right = TreeNode(3)
root.left.left = TreeNode(4)
root.left.right = TreeNode(5)

# Solutionインスタンスの作成
solution = Solution()

# 後順走査の実行
result = solution.postorderTraversal(root)
print("Postorder Traversal Result:", result)
