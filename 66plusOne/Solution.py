from typing import List


class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        # digits リストを右端（最下位桁）から順に処理する
        for i in range(len(digits) - 1, -1, -1): 
            # 現在の桁に1を加えた結果が10未満の場合
            if digits[i] + 1 != 10:
                digits[i] += 1  # 現在の桁に1を加える
                return digits   # 更新したリストをそのまま返す
            
            # それ以外（桁の繰り上がりが必要な場合）
            digits[i] = 0  # 現在の桁を0にする
            
            # もし最上位桁で繰り上がりが必要な場合
            if i == 0:  
                return [1] + digits  # 新しい桁（1）を先頭に追加したリストを返す

# ソリューションのインスタンス化
solution = Solution()

# テストケース1: 通常の繰り上がりなし
digits = [1, 2, 3]
print(solution.plusOne(digits))  # 結果: [1, 2, 4]

# テストケース2: 1桁の繰り上がり
digits = [9]
print(solution.plusOne(digits))  # 結果: [1, 0]

# テストケース3: 複数桁の繰り上がり
digits = [9, 9, 9]
print(solution.plusOne(digits))  # 結果: [1, 0, 0, 0]
