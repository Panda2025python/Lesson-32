class flashcard:
    def __init__(self, word, meaning):
        self.word = word
        self.meaning = meaning
    def __str__(self):
        return self.word+"("+ self.meaning+")"
flash = []
print("Welcome to flashcard application")
while(True):
    word = input("Enter the word you want")
    meaning = input("Enter the meaning for that word")
    flash.append(flashcard(word, meaning))
    option = int(input("Enter 0 for another flash card or 1 for next"))
    if(option):
        break
print("\nYour flashcards")
for i in flash:
    print(">", i)
    