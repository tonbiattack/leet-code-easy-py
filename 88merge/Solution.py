from typing import List


class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        # nums1の有効要素の最後を指すインデックス
        midx = m - 1  
        
        # nums2の最後を指すインデックス
        nidx = n - 1  
        
        # nums1全体の最後のインデックス
        right = m + n - 1  

        # nums2が完全にマージされるまで繰り返す
        while nidx >= 0:  
            # nums1の現在位置の値がnums2の現在位置の値より大きい場合
            if midx >= 0 and nums1[midx] > nums2[nidx]:  
                nums1[right] = nums1[midx]  # nums1の値を後ろに移動
                midx -= 1  # nums1のインデックスを左にずらす
            else:
                nums1[right] = nums2[nidx]  # nums2の値をnums1の後ろに移動
                nidx -= 1  # nums2のインデックスを左にずらす

            right -= 1  # nums1の挿入位置を1つ左にずらす

if __name__ == "__main__":
    # ソート済み配列
    nums1 = [1, 2, 3, 0, 0, 0]
    m = 3  # nums1の有効要素数
    nums2 = [2, 5, 6]
    n = 3  # nums2の要素数

    # ソリューションのインスタンスを作成してmergeを呼び出す
    solution = Solution()
    solution.merge(nums1, m, nums2, n)

    # 結果を表示
    print(nums1)  # 出力: [1, 2, 2, 3, 5, 6]
