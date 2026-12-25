def remove_fourth_character(word: str) -> str:
    word1= word[:3]
    word2 =word[5:]
    new_str = word1+word2
    return new_str

# do not modify below this line
print(remove_fourth_character("NeetCode"))
print(remove_fourth_character("Hello"))
