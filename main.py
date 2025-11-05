def main():
    import sys
    if len(sys.argv)==1:
        print(f'Usage: python3 main.py <path_to_book>')
        sys.exit(1)
    book_path = sys.argv[1]
    text = get_book_text(book_path)
    num_words = get_num_words(text)
    chars_dict = get_chars_dict(text)
    sorted_out = get_sorted(chars_dict)
    print_report(book_path, num_words, sorted_out)

def get_book_text(path):
    with open(path) as f:
        return f.read()

def get_num_words(text):
    words = text.split()
    return len(words)

def get_chars_dict(text):
    chars = {}
    for c in text:
        lowered = c.lower()
        if lowered in chars:
            chars[lowered] += 1
        else:
            chars[lowered] = 1
    return chars

def sort_out(d):
    return d['num']
def get_sorted(chars_dict):
    list_sort = []
    for ch in chars_dict:
        num = chars_dict[ch]
        list_sort.append({'char': ch, 'num': chars_dict[ch]})
    list_sort.sort(reverse=True, key=sort_out)
    return list_sort

def print_report(book_path, num_words, sorted_out):
    print('============ BOOKBOT ============')
    print(f'Analyzing book found at {book_path}...')
    print('----------- Word Count ----------')
    print(f'Found {num_words} total words')
    print('--------- Character Count -------')
    for item in sorted_out:
        if not item['char'].isalpha():
            continue
        print(f"{item['char']}: {item['num']}")
        
    print('============= END ===============')

main()
