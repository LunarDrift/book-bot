import sys

from stats import get_word_count, get_char_count, chars_dict_sort


def get_book_text(filepath):
    """Takes a filepath as input and returns the contents of the file as a string."""
    with open(filepath, encoding='utf-8-sig') as f:
        return f.read()
    

def print_report(book_path, num_words, chars_sorted_list):
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book_path}...")
    print("----------- Word Count ----------")
    print(f"Found {num_words} total words")
    print("--------- Character Count -------")
    for item in chars_sorted_list:
        if not item["char"].isalpha():
            continue
        print(f"{item['char']}: {item['num']}")

    print("============= END ===============")    


def main():
    if len(sys.argv) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    book_path = sys.argv[1] 
    text = get_book_text(book_path)
    num_words = get_word_count(text)
    chars_dict = get_char_count(text)
    chars_sorted_list = chars_dict_sort(chars_dict)
    print_report(book_path, num_words, chars_sorted_list)

main()
