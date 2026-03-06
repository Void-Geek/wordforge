import random
import string
from itertools import product, permutations, combinations

# User inputs
user_input = input("Enter words (comma separated): ").split(',')
min_len = int(input("Enter minimum length of password: "))
max_len = int(input("Enter maximum length of password: "))

# Clean words
words = [word.strip() for word in user_input if word.strip()]

# Character sets
numbers = string.digits  # "0123456789"
special_chars = string.punctuation  # All special symbols

# Open wordlist file
with open("wordlist.txt", "w") as file:
    counter = 0  # Password count
    total_words = 0  # Total number of words generated
    
    # Generate combinations of words
    all_combinations = []
    for r in range(1, len(words) + 1):  # Generate combinations of length 1 to len(words)
        all_combinations.extend(combinations(words, r))
    
    # Generate passwords for each combination
    for comb in all_combinations:
        combined_word = ''.join(comb)
        base_variations = set()
        
        # Generate case variations
        for perm in product(*([c.lower(), c.upper()] for c in combined_word)):
            base_variations.add(''.join(perm))
        
        for base in base_variations:
            for num_count in range(1, 5):  # Up to 4-digit numbers
                for sym_count in range(1, 4):  # Up to 3 symbols
                    num_variations = [''.join(p) for p in permutations(numbers, num_count)]
                    sym_variations = [''.join(p) for p in permutations(special_chars, sym_count)]
                    
                    for num in num_variations:
                        for sym in sym_variations:
                            variations = [
                                base,  # Original word
                                num + base,  # Prefix number
                                base + num,  # Suffix number
                                sym + base,  # Prefix symbol
                                base + sym,  # Suffix symbol
                                sym + base + num,  # Symbol + word + number
                                num + base + sym,  # Number + word + symbol
                                base[:len(base)//2] + sym + base[len(base)//2:],  # Insert symbol in middle
                                base[:len(base)//2] + num + base[len(base)//2:],  # Insert number in middle
                            ]
                            
                            # Filter the variations based on the length
                            for var in variations:
                                if min_len <= len(var) <= max_len:
                                    file.write(var + "\n")
                                    counter += 1
                                    total_words += 1
             
                                    if counter >= 100_000_000:
                                        print("Reached 100M passwords. Stopping.")
                                        exit()

print(f"Wordlist of {total_words} words generated, saved in 'wordlist.txt'.")
