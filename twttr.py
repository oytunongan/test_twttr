def main():
    text = str(input("Input: "))
    print(f"Output: {shorten(text)}")


def shorten(word):
    vowels = ["A", "E", "I", "O", "U", "a", "e", "i", "o", "u"]
    for c in word:
        if c in vowels:
            word = word.replace(c, "")
    return word


if __name__ == "__main__":
    main()
