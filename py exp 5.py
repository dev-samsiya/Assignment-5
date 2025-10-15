def write_text_file(path, lines):
    with open(path, 'w', encoding='utf-8') as f:
        for line in lines:
            f.write(line.rstrip('\n') + '\n')  # ensure single newline


def append_text_file(path, line):
   
    with open(path, 'a', encoding='utf-8') as f:
        f.write(line.rstrip('\n') + '\n')


def read_text_file(path):
    
    with open(path, 'r', encoding='utf-8') as f:
        return [ln.rstrip('\n') for ln in f]


# Example usage
if __name__== '_main_':
    filename = 'sample_text.txt'
    initial_lines = [
        "Hello, this is a sample file.",
        "We will write a few lines and read them back."
    ]

    print('Writing file...')
    write_text_file(filename, initial_lines)

    print('Appending a line...')
    append_text_file(filename, "This line was appended.")

    print('Reading file...')
    contents = read_text_file(filename)
    for i, line in enumerate(contents, 1):
        print(f"{i}: {line}")