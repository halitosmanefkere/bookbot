import sys
from stats import get_num_words, count_num_characters, return_sorted_dic

def get_book_text(path_to_file):
    with open(path_to_file) as f:
        file_contents = f.read()
        return file_contents

def main():
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    
    path_to_file = sys.argv[1]
    book_content = get_book_text(path_to_file)
    str_bookbot_header = "============ BOOKBOT ============"
    str_bookbot_content = f"Analyzing book found at {path_to_file}..."

    str_word_count_header = "----------- Word Count ----------"
    count = get_num_words(book_content)
    counted_str = f"Found {count} total words"
    str_char_count_header = "-------- Character Count --------"
    char_counts = count_num_characters(book_content)
    sorted_char_counts = return_sorted_dic(char_counts)
    print(str_bookbot_header)
    print(str_bookbot_content)
    print(str_word_count_header)
    print(counted_str)
    print(str_char_count_header)
    # print(counted_str)
    for item in sorted_char_counts:
        char = item["char"]
        num = item["num"]
        if char.isalpha():
            print(f"{char}: {num}\n")
    print("============= END ===============")

main()
