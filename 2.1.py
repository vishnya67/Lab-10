def flexible_average(*args):
    numeric_args = [arg for arg in args if isinstance(arg, (int, float))]
    if not numeric_args:
        return None
    return sum(numeric_args) / len(numeric_args)
print(flexible_average(10, 20, 30))