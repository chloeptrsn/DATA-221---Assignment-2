import string

file = open(file='sample-file.txt', mode='r', encoding='utf-8')
contents = file.read()
file.close()

tokens = contents.split()

final_tokens = []

for token in tokens:
    token = token.lower()
    token = token.strip(string.punctuation)

    # contains two alphabetic characters
    if sum(character.isalpha() for character in token) >= 2:
        final_tokens.append(token)



bigrams = []

for token in range(len(final_tokens) - 1):
    bigram = final_tokens[token] + " " + final_tokens[token + 1]
    bigrams.append(bigram)

bigram_counter = {}
for bigram in bigrams:
    if bigram in bigram_counter:
        bigram_counter[bigram] += 1

    else:
        bigram_counter[bigram] = 1


sorted_bigrams = sorted(bigram_counter, key=bigram_counter.get, reverse=True)

for bigram in sorted_bigrams[:5]:
    print(f"{bigram} -> {bigram_counter[bigram]}")

