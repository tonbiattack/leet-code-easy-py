from typing import List  # List型のアノテーションを使用するためのモジュール

# Solutionクラスを定義
class Solution:
    # 過半数要素を求めるメソッド
    def majorityElement(self, nums: List[int]) -> int:
        """
        majorityElement関数
        入力: 整数のリスト nums
        出力: numsの中で過半数を占める要素
        
        アルゴリズム:
        1. 配列をソートする。過半数要素は常にソート後の中央に位置するため、簡単に見つけられる。
        2. 配列の長さを取得し、中央の要素を返す。
        """
        nums.sort()  # 配列を昇順にソート
        n = len(nums)  # 配列の長さを計算
        return nums[n // 2]  # 配列の中央の要素を返す

# main 関数の定義
def main():
    """
    テストケースを用いてmajorityElementメソッドの動作を確認する関数
    """
    # テスト用の配列を定義
    test_case1 = [3, 2, 3]  # 過半数を占める要素は3
    test_case2 = [2, 2, 1, 1, 1, 2, 2]  # 過半数を占める要素は2

    # Solution クラスのインスタンスを作成
    solution = Solution()

    # Test case 1 の結果を計算
    result1 = solution.majorityElement(test_case1)
    # 結果を出力
    print(f"Test case 1: {test_case1}, Majority element: {result1}")

    # Test case 2 の結果を計算
    result2 = solution.majorityElement(test_case2)
    # 結果を出力
    print(f"Test case 2: {test_case2}, Majority element: {result2}")

# Pythonスクリプトとして直接実行された場合にmainを呼び出す
if __name__ == "__main__":
    main()
