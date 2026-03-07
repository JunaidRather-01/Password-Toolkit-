# dictionary_generator.py

# Function to generate dictionary based on base words, years, and numbers
def generate_dictionary(base_words, years, numbers):
    wordlist = []

    # Combine base words with years and numbers
    for word in base_words:
        word = word.strip()
        # Add word itself
        wordlist.append(word)
        # Word + year
        for year in years:
            year = year.strip()
            wordlist.append(f"{word}{year}")
        # Word + number
        for num in numbers:
            num = num.strip()
            wordlist.append(f"{word}{num}")
        # Word + number + year
        for num in numbers:
            for year in years:
                wordlist.append(f"{word}{num}{year}")

    # Add mutations (leet speak, uppercase)
    mutated = []
    for w in wordlist:
        mutated.append(w.lower())
        mutated.append(w.upper())
        mutated.append(w.replace('a', '@').replace('o', '0').replace('i', '1').replace('e', '3'))
    wordlist.extend(mutated)

    # Remove duplicates
    wordlist = list(set(wordlist))
    return wordlist

# Function to save wordlist to a text file
def save_wordlist(wordlist, filename="wordlist.txt"):
    with open(filename, "w") as f:
        for word in wordlist:
            f.write(word + "\n")