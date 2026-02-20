#Find the type of class of the operation:
print(type(2+3))
print(type(6/2))
print(type(2!=3))
print(type(5 or 6))
print(type(print))
print(type(print(2*2)))
print(type("abc".find))
print(type("bubu"*2))

#Indicate the result of the operation:
print([1,2,3].append("John"))

# Assume that the operations are executed in this order. What will each print display
a = 2
b = 3
c = "abc"
print(a, b, c)
print(a, b, c, sep=",")
a += 2
b == 5
print(a)
print(c*(a-b))
d = c.find("b")
print(d)
print(d and b)
print(d == True)
e = str(a) + str(b) + str(c) + str(d)
print(e)
print(e[1::2])
print(e+e[::-1])

# Q: write a function that takes the name of a text file as parameter print out the 3-letter word that starts with b
import requests

def download_book(url):
    """
    Download books from a url
    :param url: the URL for the book
    :return: None
    """
    response = requests.get(url)
    print(response.status_code)

    # Save the book with correct encoding
    with open('book.txt', 'w', encoding='utf-8') as f:
        f.write(response.text)

download_book("https://www.gutenberg.org/cache/epub/64317/pg64317.txt")

def find_3_letter_words(book_name):
    """
    Find 3 letter words starting with B
    :param book_name: the file containing the book
    :return: None
    """
    unique_words = []
    special_chars = ",.?!;'\n"
    with open('book.txt', 'r', encoding='utf-8') as f:
        for line in f:
            #remove punctutation
            for c in special_chars:
                line = line.replace(c,"")
            #break down the line into words
            words = line.split(" ")
            for word in words:
                if word not in unique_words and len(word) == 3 and word[0] == "b":
                    unique_words.append(word)
    print(unique_words)

find_3_letter_words("book.txt")
#Write a function that takes an integer as parameter and returns a list of all the divisiors of that number

def force_multiple_6():
    """
    Force multiple of 6 number
    :return: int
    """
    while True:
        num = input("Please give me a multiple of 6: ")
        try:
            num = int(num)
            if num % 6 == 0:
                return num #we are returning the number
            else:
                print("At least you gave me a number")
        except ValueError:
            print("Don't be smart, I need a number")
print(force_multiple_6())


