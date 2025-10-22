rent = int(input("Enter total rent = "))
Food_Ord = int(input("Enter total amount of Foodordered = "))
Elect = int(input("Enter total electricity unit = "))
Charge = int(input("Enter total charge per unit = "))
Person = int(input("Enter total person per room = "))

def rent_Calc(rent, Food_Ord, Elect, Charge, Person):
    Electricity_bill = Elect * Charge
    Total_amount = rent + Food_Ord + Electricity_bill
    total_perperson = Total_amount / Person
    return total_perperson

if Person == 0:
    print("Error: Person must be greater than 0")
else:
    print(f"Amount per person: {rent_Calc(rent, Food_Ord, Elect, Charge, Person)}")

#Move = input ("enter your move:Rock,Paper,Scissor")
#import random
#def game(Move):
#    if Move == "Rock":
#        items = ["Rock","scissor","Paper"]
#        Computer_Choice = random.Choice(items)
#        if  Computer_Choice == "Rock":
  #          print(f"Computer choice is {Computer_Choice}")
#            print("It's a draw")
  #      elif Computer_Choice == "scissor":
     #       print(f"Computer choice is {Computer_Choice}")
     #       print("You lose ")
      #  else:
       #     print(f"Computer choice is {Computer_Choice}")
      #      print("You win")
#    elif Move == "Paper":
   #     items = ["Rock","scissor","Paper"]
   #     Computer_Choice = random.Choice(items)
    #    if  Computer_Choice == "Paper":
      #      print(f"Computer choice is {Computer_Choice}")
       #     print("It's a draw")
        #elif Computer_Choice == "scissor":
         #   print(f"Computer choice is {Computer_Choice}")
          #  print("You lose ")
  #      else:
   #         print(f"Computer choice is {Computer_Choice}")
    #        print("You win")
    #else:
     #   items = ["Rock","scissor","Paper"]
      #  Computer_Choice = random.Choice(items)
       # if  Computer_Choice == "Scissor":
        #    print(f"Computer choice is {Computer_Choice}")
         #   print("It's a draw")
       # elif Computer_Choice == "Rock":
        #    print(f"Computer choice is {Computer_Choice}")
         #   print("You lose ")
       # else:
        #    print(f"Computer choice is {Computer_Choice}")
         #   print("You win")



