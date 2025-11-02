if __name__ == "__main__":
    print('''*******************************************************************************
          |                   |                  |                     |
 _________|________________.=""_;=.______________|_____________________|_______
|                   |  ,-"_,=""     '"=.|                  |
|___________________|__"=._o'"-._        '"=.______________|___________________
          |                '"=._o'"=._      _'"=._                     |
 _________|_____________________:=._o "=._."_.-="'"=.__________________|_______
|                   |    __.--" , ; '"=._o." ,-"""-._ ".   |
|___________________|_._"  ,. .' ' '' ,  '"-._"-._   ". '__|___________________
          |           |o'"=._' , "' '; .". ,  "-._"-._; ;              |
 _________|___________| ;'-.o'"=._; ." ' ''."' . "-._ /________________|_______
|                   | |o;    '"-.o'"=._''  '' " ,__.--o;   |
|___________________|_| ;     (#) '-.o '"=.'_.--"_o.-; ;___|___________________
____/______/______/___|o;._    "      '".o|o_.--"    ;o;____/______/______/____
/______/______/______/_"=._o--._        ; | ;        ; ;/______/______/______/_
____/______/______/______/__"=._o--._   ;o|o;     _._;o;____/______/______/____
/______/______/______/______/____"=._o._; | ;_.--"o.--"_/______/______/______/_
____/______/______/______/______/_____"=.o|o_.--""___/______/______/______/____
/______/______/______/______/______/______/______/______/______/______/_____ /
*******************************************************************************''')
    
print("Welcome to Treasure Island.")
print("Your mission is to find the treasure.\n")

print("You're at a crossroad. Where do you want to go?")
posicao = input("Type 'left' or 'right': ").lower()

if posicao == "right":
    print("\nYou fell into a hole. Game Over.")

elif posicao == "left":
    print("\nYou arrive at a lake. There's an island in the middle.")
    action = input("Type 'wait' to wait for a boat or 'swim' to swim across: ").lower()
    
    if action == "swim":
        print("\nYou were attacked by a trout. Game Over.")
    
    elif action == "wait":
        print("\nYou arrive safely at the island.")
        door = input("You see three doors: red, blue, and yellow.\nWhich door do you choose? ").lower()
        
        if door == "red":
            print("\nIt's a room full of fire. Game Over.")
        elif door == "blue":
            print("\nYou enter a room of beasts. Game Over.")
        elif door == "yellow":
            print("\nYou found the treasure! You Win!")
            print(r'''
                _.--.
            _.-'_:-'||    
        _.-'_.-::::'||    
   _.-:'_.-::::::'  ||    
 .'`-.-:::::::'     ||    
/.'`;|:::::::'      ||_
||   ||::::::'     _.;._'-._
||   ||:::::'  _.-!oo @.!-._'-.
\'.  ||:::::.-!()oo @!()@.-'_.|
 '.'-;|:.-'.&$@.& ()$%-'o.'\U||
   `>'-.!@%()@'@_%-'_.-o _.|'||
    ||-._'-.@.-'_.-' _.-o  |'||
    ||=[ '-._.-\U/.-'    o |'||
    || '-.]=|| |'|      o  |'||
    ||      || |'|        _| ';
    ||      || |'|    _.-'_.-'
    |'-._   || |'|_.-'_.-'
     '-._'-.|| |' `_.-'
         '-.||_/.-'
            ''')
        else:
            print("\nThat door doesn't exist. Game Over.")

else:
    print("\nInvalid choice. Game Over.")

