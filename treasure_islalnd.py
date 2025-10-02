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

opt_1 = input("There is a two-way path after 10 ft, one goes left and one goes right. \n"
              "Which way you pick? Type in Left or Right? ")
if opt_1 == "Left" or opt_1 == "left":
    opt_2 = input("There is a water canal, would you swim to reach end or wait? Type in Swim or Wait ")
    if opt_2 == "Wait" or opt_2 == "wait":
        opt_3 = input("Now that you waited there was a stair under the canal of water\n"
                      "There are 3 doors, in three colors: Red, Blue and Yellow. Which color do you choose?\n"
                      "Type in Red, Blue or Yellow ")
        if opt_3 == "Red" or opt_3 == "red":
            print("Burny by fire. Game Over.")
        elif opt_3 == "Blue" or opt_3 == "blue":
            print("Eaten by beasts. Game Over.")
        elif opt_3 == "Yellow" or opt_3 == "yellow":
            print("You Win!")
        else:
            print("Game Over!")
    else:
        print("Attacked by trout. Game Over.")

else:
    print("Fall into a hole. Game Over.")