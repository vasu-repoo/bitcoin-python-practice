def word_counter():
    text = input("Enter a sentence: ")

    words = text.lower().split()
    word_count = {}

    for word in words:
        word = word.strip(".,!?:;\"'")
        if word in word_count:
            word_count[word] += 1
        else:
            word_count[word] = 1

    print("\nWord Frequency:")
    for word, count in word_count.items():
        print(f"{word}: {count}")

word_counter()