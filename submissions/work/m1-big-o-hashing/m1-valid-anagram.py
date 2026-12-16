
def is_anagram(s, t):
    if len(s) != len(t):
        return False

    count = {}

    for letter in s:
        count[letter] = count.get(letter, 0) + 1

    for letter in t:
        if letter not in count or count[letter] == 0:
            return False
        count[letter] -= 1

    return True


print(is_anagram("anagram", "nagaram"))
print(is_anagram("rat", "car"))
