class pair_elements():
    def two_sum(self, nums, target):
        lookup = {}

        for i, num in enumerate(nums):
            if target - num in lookup:
                return (lookup[target - num], i)
            lookup[num] = i

value = int(input("Enter sum for which you want to make this search:- "))

x = []

while True:
    a = input("Enter number for List A (or 'done'): ").lower()
    if a == "done":
        break

    x.append(int(a))

print("index1=%d, index2=%d" % pair_elements().two_sum(x, value))