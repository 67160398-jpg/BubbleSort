class BubbleSort:
    def __init__(self, data):
        self.storage = data

    def display(self):
        print("Current data:", self.storage)

    def sort(self):
        n = len(self.storage)
        for i in range(n):
            swapped = False
            for j in range(0, n - i - 1):
                if self.storage[j] > self.storage[j+1]:
                    self.storage[j], self.storage[j+1] = self.storage[j+1], self.storage[j]
                    swapped = True
            print("After round ", i+1,":", self.storage)
            if not swapped:
                break
if __name__ == "__main__":
    nums = [64, 34, 25, 12, 22, 11, 90]
    sorter = BubbleSort(nums)

    print("Before sorting:")
    sorter.display()
    print()
    sorter.sort()
    print()
    print("After sorting")
    sorter.display()