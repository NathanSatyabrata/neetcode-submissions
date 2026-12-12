class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        seen = set()
        for i in range(len(arr)):
            if i == len(arr) - 1:
                arr[i] = -1
                break
            largest = arr[i + 1]
            for j in range(i + 1, len(arr)):
                if arr[j] > largest:
                    largest = arr[j]
            arr[i] = largest
        return arr

        