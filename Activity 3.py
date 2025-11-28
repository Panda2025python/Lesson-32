import random
class fruitquiz:
    def __init__(self):
        self.fruits={"apple":"red",
                     "orange":"orange",
                     "watermelon":"green",
                     "banana":"yellow"}
    def quiz(self):
        while(True):
            fruit, color = random.choice(list(self.fruits.items()))
            print("What is the colour of{}".format(fruit))
            user_answer = input()
            if(user_answer.lower() == color):
                print("correct answer")
            else:
                print("wrong answer")
            option = int(input("Enter 0 to play again or 1 to continue"))
            if(option):
                break
print("welcome to fruit quiz")
fq = fruitquiz()
fq.quiz()