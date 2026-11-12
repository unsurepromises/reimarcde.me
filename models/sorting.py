class BaseSorter:
    def __init__(self):
        self.steps = []
        self.comparisons = 0
        self.swaps = 0

    def _record(self, arr, active=None, note=""):
        self.steps.append({
            "array": arr.copy(),
            "active": active or [],
            "note": note
        })


class BubbleSort(BaseSorter):
    def sort(self, arr):
        arr = arr.copy()
        n = len(arr)
        self._record(arr, note="Initial array")

        for i in range(n):
            swapped = False
            for j in range(0, n - i - 1):
                self.comparisons += 1
                if arr[j] > arr[j + 1]:
                    arr[j], arr[j + 1] = arr[j + 1], arr[j]
                    self.swaps += 1
                    swapped = True
                    self._record(arr, [j, j + 1], f"Swapped {arr[j+1]} and {arr[j]}")
            if not swapped:
                break
        return arr


class SelectionSort(BaseSorter):
    def sort(self, arr):
        arr = arr.copy()
        n = len(arr)
        self._record(arr, note="Initial array")

        for i in range(n):
            min_idx = i
            for j in range(i + 1, n):
                self.comparisons += 1
                if arr[j] < arr[min_idx]:
                    min_idx = j
            if min_idx != i:
                arr[i], arr[min_idx] = arr[min_idx], arr[i]
                self.swaps += 1
                self._record(arr, [i, min_idx], f"Placed min {arr[i]} at index {i}")
        return arr


class InsertionSort(BaseSorter):
    def sort(self, arr):
        arr = arr.copy()
        self._record(arr, note="Initial array")

        for i in range(1, len(arr)):
            key = arr[i]
            j = i - 1
            while j >= 0:
                self.comparisons += 1
                if key < arr[j]:
                    arr[j + 1] = arr[j]
                    self.swaps += 1
                    j -= 1
                else:
                    break
            arr[j + 1] = key
            self._record(arr, [j + 1], f"Inserted {key} at index {j + 1}")
        return arr


class MergeSort(BaseSorter):
    def sort(self, arr):
        arr = arr.copy()
        self._record(arr, note="Initial array")
        self._merge_sort(arr, 0)
        return arr

    def _merge_sort(self, arr, offset):
        if len(arr) > 1:
            mid = len(arr) // 2
            L = arr[:mid]
            R = arr[mid:]

            self._merge_sort(L, offset)
            self._merge_sort(R, offset + mid)

            i = j = k = 0
            while i < len(L) and j < len(R):
                self.comparisons += 1
                if L[i] <= R[j]:
                    arr[k] = L[i]
                    i += 1
                else:
                    arr[k] = R[j]
                    j += 1
                self.swaps += 1
                k += 1

            while i < len(L):
                arr[k] = L[i]
                i += 1
                k += 1
                self.swaps += 1

            while j < len(R):
                arr[k] = R[j]
                j += 1
                k += 1
                self.swaps += 1

            # Sync slice into the latest full snapshot for visualization
            full = self.steps[-1]["array"].copy()
            full[offset:offset + len(arr)] = arr
            self._record(full, list(range(offset, offset + len(arr))), f"Merged {arr}")


class QuickSort(BaseSorter):
    def sort(self, arr):
        arr = arr.copy()
        self._record(arr, note="Initial array")
        self._quick_sort(arr, 0, len(arr) - 1)
        return arr

    def _quick_sort(self, arr, low, high):
        if low < high:
            p = self._partition(arr, low, high)
            self._quick_sort(arr, low, p - 1)
            self._quick_sort(arr, p + 1, high)

    def _partition(self, arr, low, high):
        pivot = arr[high]
        i = low - 1
        for j in range(low, high):
            self.comparisons += 1
            if arr[j] <= pivot:
                i += 1
                if i != j:
                    arr[i], arr[j] = arr[j], arr[i]
                    self.swaps += 1
                    self._record(arr, [i, j], f"Swapped {arr[i]} and {arr[j]} (pivot {pivot})")
        if i + 1 != high:
            arr[i + 1], arr[high] = arr[high], arr[i + 1]
            self.swaps += 1
            self._record(arr, [i + 1, high], f"Placed pivot {pivot} at index {i + 1}")
        return i + 1