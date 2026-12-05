class Solution:
    def spiralOrder(self, matrix: list[list[int]]) -> list[int]:

        L = 0
        R = len(matrix[0])
        T = 0
        B = len(matrix)

        result = []
        while L < R and T < B:

            # L to R
            for i in range(L, R):
                result.append(matrix[T][i])
            T += 1

            # T to B
            for i in range(T, B):
                result.append(matrix[i][R - 1])
            R -= 1

            if L >= R or T >= B:
                break

            # R to L
            for i in range(R - 1, L - 1, -1):
                result.append(matrix[B - 1][i])
            B -= 1

            # B to T
            for i in range(B - 1, T - 1, -1):
                result.append(matrix [i][L])
            L += 1

        return result

if __name__ == "__main__":
    matrix = [[7],[9],[6]]
    result = Solution().spiralOrder(matrix)
    print(result)