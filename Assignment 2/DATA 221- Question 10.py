def find_line_containing(filename, keyword):
    match = []
    keyword = keyword.lower()

    try:
        with open(filename, 'r', encoding='utf-8') as file:
            for i, line in enumerate(file, start = 1):
                if keyword in line.lower():
                    match.append((i, line.strip()))

    except FileNotFoundError:
        print(f"File {filename} not found.")

    return match


filename = "sample-file.txt"
keyword = "lorem"

find_match = find_line_containing(filename, keyword)

print(f"Total matches found: {len(find_match)}")

for line_number, line_text in find_match:
    print(f"{line_number}: {line_text}")


