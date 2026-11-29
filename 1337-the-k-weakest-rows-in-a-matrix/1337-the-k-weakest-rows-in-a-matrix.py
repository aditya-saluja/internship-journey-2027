class Solution:
    def kWeakestRows(self, mat, k):
        arr = []

        for i in range(len(mat)):
            count = sum(mat[i])
            arr.append((count, i))

        arr.sort()

        ans = []

        for i in range(k):
            ans.append(arr[i][1])

        return ans