# Function that returns the indices of words
# containing the character x
def words_with_char(words, x):
    
    # Create an empty list to store matching indices
    result = []

    # Loop through the list with both index and word
    for i, word in enumerate(words):
        
        # Check if the character x exists in the current word
        if x in word:
            
            # Add the index to the result list
            result.append(i)

    # Return the list of matching indices
    return result


# Example Usage
words = ["batman", "superman"]
x = "a"

print(words_with_char(words, x))   # Output: [0, 1]


words = ["black panther", "hulk", "black widow", "thor"]
x = "a"

print(words_with_char(words, x))   # Output: [0, 2]


words = ["star-lord", "gamora", "groot", "rocket"]
x = "z"

print(words_with_char(words, x))   # Output: []

