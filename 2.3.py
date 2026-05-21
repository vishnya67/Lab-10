def find_max(lst):
    if len(lst) == 1:
        return lst[0]
    a = find_max(lst[1:])
    if lst[0] > a:
        return lst[0]
    else:
        return a
numbers = [3, 7, 2, 9, 1]
print(find_max(numbers))