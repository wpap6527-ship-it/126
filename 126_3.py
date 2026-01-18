import random
class fruit:
    def __init__(self):
        self.fruits={'apple':'red',
                     'banana':'yellow',
                     'mango':'orange',
                     'grapes':'green'}
    def quiz (self):
     while(True):
      fruit,color=random.choice(list(self.fruits.items()))
      print("what is the color {}".format(fruit))
      user_answer=input()
      if(user_answer.lower()==color):
         print("correct anwer")
      else:
         print("wrong answer")
      option=int(input("enter 0 if you want ot add another flashback otherwise enter 1 "))
      if (option):
          break 
      
print("welcome to fruit quiz")
fq=fruit()
fq.quiz()