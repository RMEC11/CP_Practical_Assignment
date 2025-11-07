from collections import Counter

nums = [2, 4, 7, 4, 2, 3, 7,9]


def first_non_rep(lst):
    count = Counter(lst)
    for num in lst:
        if count[num] == 1:
            print(f"First non repetative number:-{num}")
            break


first_non_rep(nums)
