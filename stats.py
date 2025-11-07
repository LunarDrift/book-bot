def get_word_count(text):
    """Accepts text as a string, and returns the number of words in the string."""
    words = text.split()
    return len(words)


def get_char_count(text):
    """Takes text as a string, and returns, as a dictionary, the number of times each character (including symbols and spaces), appears in the string."""
    char_count = {}
    for char in text:
        lower_char = char.lower()
        if lower_char in char_count:
            char_count[lower_char] += 1
        else:
            char_count[lower_char] = 1
    return char_count


def sort_on(d):
    return d["num"]


def chars_dict_sort(num_chars_dict):
    sorted_list = []
    for ch in num_chars_dict:
        sorted_list.append({"char": ch, "num": num_chars_dict[ch]})
    sorted_list.sort(reverse=True, key=sort_on)
    return sorted_list