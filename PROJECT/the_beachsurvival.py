print("====================================")
print("      OPERATION: LAST SIGNAL")
print("====================================")
print()
print("        A Survival Simulator")
print()
input("press Enter to continue....")
import random
#this is for menu
won = True
quiet = False
while True: 
    print("====================================")
    print("             MAIN MENU")
    print("====================================")
    print()
    print("1. Start New Game")
    print("2. How to Play")
    print("3. Story")
    print("4. Exit")
    print()
    health = 100
    hunger = 60
    energy = 100
    water = 100
    # day =1
    wood = 0
    berries = 0
               
    fish = 0
    stone = 0
    medicine = 0
    food = 0
    inv = 0
    op1 = int(input("choose an option:   "))
    match op1:
        case 1:
            print("_"*100)
            print(" "*45,"game started :")
            print("_"*100)
            day = 1
            while day<=7:
                action = 3
                print("~"*40)
                
                print("DAY --",day)
                print()
                print("Health : ",health)
                print("Hunger : ",hunger)
                print("Water level : ",water)
                print("Energy : ",energy)
                print("~"*40)
                print()
                while action>0:
                    if hunger > 100:
                       hunger = 100
                    print("-----------------------")
                    print("   Actions Left =",action)
                    print("-----------------------")
                    print("1.Forest 🌴")
                    print("2.Sea 🌊")
                    print("3. Rocky Cliffs .🪨")
                    print("4.Crash site ✈ ")
                    print("5.Cave")
                    
                    op2 =  int(input("choose an option:   "))
                    match op2:
                        case 1:
                   #       
                            print("\nYou entered the Forest...")
                        
                            event = random.randint(1, 4)

                            if event == 1:
                                print("🌳 You found wood!")
                                wood += 2
                                energy -= 10
                                hunger-=7
                        
                            elif event == 2:
                               print("🍓 You found berries!")
                               hunger+=15
                               energy -= 5
                               water+=2

                            elif event == 3:
                                print("🐍 A snake bit you!")
                                health -= 7
                                energy -= 8
                                hunger-=5
                                water-=5
                        
                            elif event == 4:
                                print("🐗 A wild bear attacked!")

                                ch = int(input("1. Run\n2. Fight\nChoose: "))

                                if ch == 1:
                                    print("You escaped!")
                                    health -= 5
                                    energy -= 15
                                    hunger-=10
                                    water-=7

                                elif ch == 2:
                                    fight = random.randint(1, 2)

                                    if fight == 1:
                                       print("You defeated the boar!")
                                       energy-=15
                                       health-=5
                                       hunger-=10
                                       water-=5

                                    else:
                                       print("The boar injured you!")
                                       health -= 20
                                       energy-=20
                                       water-=10
                                       hunger-=10
                        #second choice 
                        case 2:
                            print("\n🌊 You head towards the sea...")
                            print("The waves crash against the rocks...")
                           

                            event = random.randint(1,4)

                            if event == 1:
                                print("\n Lucky! You caught two fish.")
                                hunger += 10
                                energy += 2
                                water-=8
                                health-=3

                            elif event == 2:
                               print("\n🦀 A crab pinches your hand while searching for food.")
                               health -= 10
                               energy -= 5
                               hunger-=10

                            elif event == 3:
                               print("\n A huge wave knocks you down.")
                               health -= 10
                               energy -= 10
                               water-=5
                               hunger-=6

                            elif event == 4:
                                print("\n🥥 You found a coconut floating near the shore.")
                                hunger += 5
                                energy -= 5
                                health-=2
                                water+=10
                        #third option
                        case 3:
                            print("\n🪨 You climb towards the rocky cliffs...")

                            event = random.randint(1,4)
                           
                            if event == 1:
                                print("\n🦅 You discover a bird's nest with eggs.")
                                hunger +=7
                                energy -= 10
                                water-=5
                                health-=2

                            elif event == 2:
                                print("\n🌿 Find edible mountain berries.")
                                hunger -=5
                                energy -= 5
                                water-=5

                            elif event == 3:
                                print("\n🪨 You slip while climbing")
                                energy -= 10
                                health-=8

                            elif event == 4:
                                print("\n📦 You discover an abandoned backpack.")
                                medicine += 1
                                hunger-=5
                                energy -=5
                    #case 4 forth option
                        case 4:
                            print("\n✈ You return to the crash site...")
                            event = random.randint(1,4)

                            if event == 1:
                                print("\n🥫 You found two emergency food packets.")
                                hunger-=10
                                energy -= 5


                            elif event == 2:
                                print("\n💊 You found a first-aid kit.")
                                medicine += 2
                                energy -= 10
                                hunger-=5
                                health+=2


                            elif event == 3:
                                print("\n💧 You found an unopened water bottle.")
                                water += 20
                                energy -= 7
                                hunger-=5
                            elif event == 4:
                                print("\n⚠️ While searching the wreckage, a sharp metal sheet cuts your hand.")
                                health -= 15
                                energy-=7
                        case 5:
                            print("\n🕳 You entered the dark cave...")

                            event = random.randint(1,4)
                        
                            if event == 1:
                                print("\n💊 You found hidden medical supplies.")
                                medicine += 3
                                energy -= 5
                                water-=3


                            elif event == 2:
                                print("\n🥫 You found food left behind by previous explorers.")
                                hunger+=5
                                energy -= 5
                                water-=5


                            elif event == 3:
                                print("\n🦇 A swarm of bats attacks you.")
                                health -= 10
                                energy -= 10
                                water-=20


                            elif event == 4:
                                print("\n🪨 Loose rocks fall from above.")
                                health -= 10
                                energy -= 7
                                water-=3

                    action-=1           
                #Missing death check 
                    if health <= 0 or hunger <= 0 or water <= 0 or energy <= 0:
                        print("GAME OVER")
                        won = False
                        break     
                # action-=1
                if won==False:
                    break
                print("\n" + "=" * 50)
                print("🌙 Night Falls...")
                print("=" * 50)
                print("You build a small shelter and rest for the night...")
                
                hunger -= 15
                water -= 8
                energy += 2
                if hunger > 100:
                     hunger = 100
                if energy>100:
                    energy=100
                if hunger < 0:
                    hunger = 0
                if water < 0:
                    water = 0
                if water > 100:
                    water = 100

                print("\nAfter resting...")
                print("Health :", health)
                print("Hunger :", hunger)
                print("water :", water)
                print("Energy :", energy)

                if health <= 0 or hunger <= 0 or water <= 0 or energy <= 0:
                   print("GAME OVER")
                   won = False
                   break
                day+=1
            if won==False:
                break
            input("\nPress Enter to continue to the next day...")
                
            if day>7:
                print("(❁´◡`❁) Rescue time has arrived you will reach home soon ....")
                break

        case 2:
            print("~"*40)
            print("             HOW TO PLAY       ")
            print("~"*40)
            print()
            print("• Survive until rescue arrives.")
            print("• You have 3 actions each day.")
            print("• Every action affects your condition.")
            print("• If Health, Hunger, water level, or Energy reaches 0, the game ends.")
            print()
            s = input("do you want to continue playing y/n :").lower()
            if s=="y":
                continue
            else:
                quiet = True
                break
        
        case 3:
            print("~"*40)
            print("              STORY                 ")
            print("~"*40)
            print()
            print("you are in an unknown island.")
            print()
            print("The rescue team is searching for your last known location.")
            print()
            print("until they arrive stay alive..")
        case 4:
            print("Thank you for playing !!!")
            break
        case _:
            print("invalid choice :")
            continue
    print()
    if won ==False:
       break  
if quiet==False:
    if  won:
       print("congratulations you survived..")
    else:
        print("*"*40)
        print("          ! you lost the game! ")
        print("*"*40)
else:
    print("YOU EXITED THE GAME  (^///^)")
    print()
    print()
# while True:
    # print