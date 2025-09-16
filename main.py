from stats import *

  
def main():
    book_text = get_book_text("books/frankenstein.txt")
    print(book_text)  # Print the book to console



get_book_words("books/frankenstein.txt")
print(sort_book_stats("books/frankenstein.txt"))
