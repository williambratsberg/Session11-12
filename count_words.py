# TOP 5
# 1: the, 2: a, 3: of, 4: if, 5: and

def count_unique_words(filename):
    word_dict = {}
    special_chars = ".,';?!\n"
    with open(filename, encoding='utf-8') as f:
        for line in f:
            line = line.lower() # The is the same as the
            for c in special_chars: # remove special chars
                line = line.replace(c, "") # remove special chard
            words = line.split(" ") #extract words
            for word in words:
                if len(word) == 0:
                    continue
                if word not in word_dict: #if its the first time i add it
                    word_dict[word] = 1
                else: # otherwise I increase the counter
                    word_dict[word] = word_dict[word] + 1
    return word_dict

#print(count_unique_words("book.txt"))

def get_most_frequent_words(word_dict):
    common_words =[]
    frequencies = list(word_dict.values())
    frequencies.sort(reverse = True)
    frequencies = frequencies[:10] #just care about the 10 most common
    for freq in frequencies:
        for key, value in word_dict.items():
            if freq == value:
                common_words.append(f"{key}:{value}")
                #word_dict.pop(key)
    return common_words

print("Unique words in Great Gatsby:", len(count_unique_words("book.txt")) )
unique_words = count_unique_words("book.txt")
print(get_most_frequent_words(unique_words))