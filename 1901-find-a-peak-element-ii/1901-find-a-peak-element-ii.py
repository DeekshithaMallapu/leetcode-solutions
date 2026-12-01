class Solution:
    def findPeakGrid(self, mat):
        m, n = len(mat), len(mat[0])

        left, right = 0, n - 1

        while left <= right:
            mid = (left + right) // 2

            max_row = 0

            for i in range(m):
                if mat[i][mid] > mat[max_row][mid]:
                    max_row = i

            if mid > 0 and mat[max_row][mid - 1] > mat[max_row][mid]:
                right = mid - 1

            elif mid < n - 1 and mat[max_row][mid + 1] > mat[max_row][mid]:
                left = mid + 1

            else:
                return [max_row, mid]