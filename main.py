from stats import *
import sys
import time
  
def main():
    book_text = get_book_text("books/frankenstein.txt")
    print(book_text)  # Print the book to console

if len(sys.argv) < 2:
    print("Missing path to file e.g: python3 main.py <path_to_book>")
    sys.exit(1)
elif len(sys.argv) > 2:
    print("Incorrect path to file e.g: <books/example.txt>")
    sys.exit(1)
else:
    filepath = sys.argv[1]  # extracts the filename from the file path 
    slashindex = filepath.find("/")
    filenamelength = len(filepath) - slashindex - 1
    filename = filepath[-filenamelength:]
    print(f"loading {filename}...")
    time.sleep(3)
    
get_book_words(filepath)
sort_book_stats(filepath)
