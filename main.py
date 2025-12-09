# 16
scores = [65, 85, 45, 95, 70]
high_scores = [score for score in scores if score > 70]
print(high_scores)

# 17
texts = ["hello", "123", "world", "456"]
words_only = [word for word in texts if word.isalpha()]
print(words_only)

# 18
filtered = [x for x in range(1, 21) if x % 3 == 1]
print(filtered)

# 19
words = ["apple", "banana", "pear"]
first_last = [word[0] + word[-1] for word in words]
print(first_last)

# 20
list1 = [1, 2, 3]
list2 = [4, 5, 6]
summed = [a + b for a, b in zip(list1, list2)]
print(summed)
