is_palindrome = lambda s: (lambda processed: processed == processed[::-1])("".join(s.lower().split()))
print(is_palindrome("Anna"))
