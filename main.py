
DELIMITER = ","


def collectWords():
    Words = ""

    while True:
        Word = input("Insert word(empty stops): ")

        if Word == "":
            break

        if Words != "":
            Words += DELIMITER

        Words += Word

    return Words


def analyseWords(Words):
    if Words == "":
        WordList = []
    else:
        WordList = Words.split(DELIMITER)

    WordCount = len(WordList)
    CharacterCount = sum(len(Word) for Word in WordList)

    if WordCount == 0:
        AverageWordLength = 0
    else:
        AverageWordLength = CharacterCount / WordCount

    print(f"- {WordCount} Words")
    print(f"- {CharacterCount} Characters")
    print(f"- {AverageWordLength:.2f} Average word length")


def main():
    print("Program starting.")

    Words = collectWords()
    analyseWords(Words)

    print("Program ending.")


main()