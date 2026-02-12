file = open(file='sample-file.txt', mode='r', encoding='utf-8')
lines = file.readlines()
file.close()

new_lines_dictionary = {}

for line_number, line in enumerate(lines, start = 1):
    new_line = ''.join(character.lower() for character in line if character.isalnum())

    if new_line:
        if new_line not in new_lines_dictionary:
            new_lines_dictionary[new_line] = [(line_number, line.rstrip())]

        else:
            new_lines_dictionary[new_line].append((line_number, line.rstrip()))

near_duplicate_lines = [value for value in new_lines_dictionary.values() if len(value) > 1]

for i, duplicate_set in enumerate(near_duplicate_lines[:2], start = 1):
    for line_number, original_line in duplicate_set:
        print(f"{line_number}: {original_line}")



