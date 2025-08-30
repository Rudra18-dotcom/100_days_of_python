print(r'''
*******************************************************************************
          |                   |                  |                     |
 _________|________________.=""_;=.______________|_____________________|_______
|                   |  ,-"_,=""     `"=.|                  |
|___________________|__"=._o`"-._        `"=.______________|___________________
          |                `"=._o`"=._      _`"=._                     |
 _________|_____________________:=._o "=._."_.-="'"=.__________________|_______
|                   |    __.--" , ; `"=._o." ,-"""-._ ".   |
|___________________|_._"  ,. .` ` `` ,  `"-._"-._   ". '__|___________________
          |           |o`"=._` , "` `; .". ,  "-._"-._; ;              |
 _________|___________| ;`-.o`"=._; ." ` '`."\ ` . "-._ /_______________|_______
|                   | |o ;    `"-.o`"=._``  '` " ,__.--o;   |
|___________________|_| ;     (#) `-.o `"=.`_.--"_o.-; ;___|___________________
____/______/______/___|o;._    "      `".o|o_.--"    ;o;____/______/______/____
/______/______/______/_"=._o--._        ; | ;        ; ;/______/______/______/_
____/______/______/______/__"=._o--._   ;o|o;     _._;o;____/______/______/____
/______/______/______/______/____"=._o._; | ;_.--"o.--"_/______/______/______/_
____/______/______/______/______/_____"=.o|o_.--""___/______/______/______/____
/______/______/______/______/______/______/______/______/______/______/_____ /
*******************************************************************************
''')
print("Welcome to Treasure Island.")
print("Your mission is to find the treasure.")

choice = input("You're at a cross road. Where do you want to go? \n  Type left or right \n")

if choice == "right":
    print("You fell into a hole which was once digged by yourself, Game Over! ")

else:
    print("Wahh bhai zindagi me tune pehli bar koi sahi rasta chuna. \n ")

    choice2 = input('You have come to the lake. '
                    'There is an island in the middle of the lake. ' 
                    'Type "wait" to wait for the boat. '
                    'Type "swim" to swim across. ').lower()
    if choice2 == "swim":
        print("Attacked by island monster, Game Over! ")

    else:
        print('Right choice, Super proud of you. Now you are only one choice away from the treasure. \n')

        door = input('Which door. You have three choices now. "Red", "Blue", and "Yellow" ')

        if door == "Red":
            print("Burned by fire, Game Over! \n")

        elif door == "Blue":
            print("Eaten by beasts, Game Over! \n")

        elif door == "Yellow":
            print("7 croreeeee!!!!! You did it, You Win!! \n")

        else:
            ("Game Over ho jata hai aisa sidha kuch bhi nahi karneka jo bola jaaye na utna hi kar khudka jyada dimag mat chala samjhaa ")


