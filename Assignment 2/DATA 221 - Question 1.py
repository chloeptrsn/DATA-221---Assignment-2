import string

file = open(file='sample-file.txt', mode='r', encoding='utf-8')
contents = file.read()
file.close()

tokens = contents.split()

final_tokens = []

for token in tokens:
    token = token.lower()
    token = token.strip(string.punctuation)

    if sum(char.isalpha() for char in token) >= 2:
        final_tokens.append(token)

word_count = {}

for word in final_tokens:
    if word in word_count:
        word_count[word] += 1

    else:
        word_count[word] = 1

words_sorted = sorted(word_count, key=word_count.get, reverse=True)

for word in words_sorted[:10]:
    print(f"{word} -> {word_count[word]}")

