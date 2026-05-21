words = ["cat", "elephant", "dog", "house", "algorithm"]
filtered_words = list(filter(lambda word: len(word) > 4, words))
print(filtered_words)