def get_book_text(filepath): # Funtion to store the text from a book
    with open(filepath) as f:
        return f.read()
    
def get_book_words(filepath): # Funtion to get the num of words in a book
    book_text = get_book_text(filepath)
    book_words = book_text.split()
    return print(f"Found {len(book_words)} total words")

def get_book_char(filepath): # Funtion to return the number of how many of each character are in the book
    book_text = get_book_text(filepath).lower()
    book_chars = {}
    for char in book_text:
        if char in book_chars:
            book_chars[char] += 1
        else:
            book_chars[char] = 1
    return book_chars

def sort_on(item):
     return(item["num"])

def sort_book_stats(filepath):                                                                          
    char_dict = get_book_char(filepath)
    char_list = [{'char': key, 'num': value} for key, value in char_dict.items()]
    char_list.sort(reverse=True, key=sort_on)
    for item in char_list:
        if item["char"].isalpha():
            print(f"{item["char"]}: {item["num"]}")
   
   # char_list = list(char_dict.items())
   # char_list.sort(reverse=True, key=sort_on)
   # individual_dicts = []
   # for char, count in char_list:
   #     if char.isalpha():  # Only include alphabetic characters
   #         individual_dicts.append({char: count})
   # return individual_dicts
   
   
   
   
   
   
   




        

