words_with_char()

A Python function that returns the indices of words containing a specified character.

Description

The words_with_char() function accepts:

words: a list of strings
x: a character to search for

It returns a list of indices representing the words that contain the character x.

The indices can be returned in any order.

Function Definition
def words_with_char(words, x):
    result = []

    for i, word in enumerate(words):
        if x in word:
            result.append(i)

    return result
Parameters
Parameter	Type	Description
words	list[str]	A list of strings
x	str	A character to search for
Returns
Type	Description
list[int]	A list of indices of words containing x
Example Usage
words = ["batman", "superman"]
x = "a"

print(words_with_char(words, x))
Output
[0, 1]
words = ["black panther", "hulk", "black widow", "thor"]
x = "a"

print(words_with_char(words, x))
Output
[0, 2]
words = ["star-lord", "gamora", "groot", "rocket"]
x = "z"

print(words_with_char(words, x))
Output
[]
How It Works
Create an empty list called result
Loop through the list using enumerate() to get:
the index
the word
Check if the character x exists in the word
If it does, append the index to result
Return the final list
Complexity
Time Complexity: O(n)
Space Complexity: O(k)

Where:

n is the number of words
k is the number of matching indices