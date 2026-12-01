import time
import random
while True:
    # Reset game state
    hp=100
    gold=0
    sword=False
    shield=False
    knife=False
    magicstone=False
    torch=False
    temple_key=False
    game_over=False

    print("⚠️ WARNING: Press ENTER whenever prompted to continue.")
    input("Press ENTER to start...")

    print()
    print("╔════════════════════════════════════════╗")
    print("║                                        ║")
    print("║        🏛️ THE SEALED SANCTUM 🏛️          ║")                        
    print("║                                        ║")
    print("║       Escape... or remain forever.     ║")
    print("║                                        ║")
    print("╚════════════════════════════════════════╝")
    print("        A Text-Based Adventure")
    print()
    print("🎯 Goal: Escape the Sanctum.")
    input("\nPress ENTER to begin...")

    print("\n" * 2)

    print("🌑 Darkness...")
    
    print()
   
    print()
    print("🏛️ You are trapped inside the Sanctum.")
    print()
    print(" Many entered  None returned.")
    print()
    print("The only way out...")
    print("...is forward.")

    input("\nPress ENTER to continue...")

    print("\n" * 2)

    print("════════════════ PLAYER STATUS ════════════════")
    print()
    print("❤️ Health : 100 / 100")
    print("🪙 Gold   : 0")
    print()
    print("🎯 Objective")
    print("Escape the Sanctum alive.")
    print()
    print("🎒 Inventory")
    print("Empty")
    print("═══════════════════════════════════════════════")

    input("\nPress ENTER to continue...")
    print("\n" * 1)
    print("^"*35)
    print()
    print("💥 THUD!")
    print()
    print("There is no way back.")
    print()
   
    print("☠️ A Skeleton Warrior rises before you!")
    print()
    print("Weapons lie scattered on the floor.")
    print("^"*35)
    print()
    print("1. 🗡️ Rusty Sword")
    print("2. 🛡️ Wooden Shield")
    print("3. 🔪 Knife")
    print()
    while True:
      print("-*"*30)
      weapon = int(input("Choose your weapon (1-3): "))
      print("-*"*30)
      print()
      match weapon:
        case 1:
           print("🗡️ Rusty Sword equipped.")
           input("\nPress ENTER to continue...")
           sword=True
           hp-=10
           gold+=15
           print("~"*30)
           print("⚔️ The battle begins...")
           print()
           print(f" The Skeleton crumbles into dust")
           
           
           print(f"🪙 You found {gold} Gold.")
           print()
           print("✨ Rusty Sword added to your inventory.")
          
           print(f"❤️ Health: {hp}")
           print(f"🪙 Gold: {gold}")
           print("~"*30)
           break

        case 2:

           print(" 🛡️ Wooden Shield equipped.")
           input("\nPress ENTER to continue...")
           shield=True
           hp-=5
           gold+=5
           print("⚔️ The battle begins...")
           print("~"*30)
        
           print(f" The Skeleton crumbles into dust!")
           print()
           print("✨ Wooden Shield added to your inventory.")
           
           print(f"❤️ Health: {hp}")
           print(f"🪙 Gold: {gold}")
           print("~"*30)
           break

        case 3:
           hp-=20
           gold+=25
           print(" 🔪 Small Knife equipped.")
           input("\nPress ENTER to continue...")
           knife =True

           print("⚔️ The battle begins...")
           print("~"*30)
           print()
           print(f"The Skeleton crumbles into dust.!")
          
           
           print("✨  Small Knife added to your inventory.")
         
           print(f"❤️ Health: {hp}")
           print(f"🪙 Gold: {gold}")
           print("~"*30)
           break
        case _:

         print("😒😑 Invalid choice")
         print()
         print(f"❤️ Health: {hp}")
         print()
         print("choose  again.")
    #weapon stage completed
    print()
    
    print("-"*60)
    print()
    print("🚪 The stone door slowly opens.")
    print()
    
    input("press enter to continue...")
    
    print("╔══════════════════════════════╗")
    print("║                              ║")
    print("║       🪨 STONE TABLET 🪨    ║")
    print("║                              ║")
    print('║  "Only the wise may pass."   ║')
    print("║                              ║")
    print("╚══════════════════════════════╝")    
    print("^"*30)

    while True:
       print("📜 The inscription reads...")
       print()
       print("I cannot be seen,")
       print("cannot be touched,")
       print("yet I consume everything ")
       print()
       print("WHO AM I?")
       print()
       print("~"*30)
       print("1. ✍️ Answer")
       print("2. 💰 Buy a hint (-10 Gold)")
       print()
       print("~"*30)
       print("-"*35)
       ch = int(input("What would you choose? "))
       print("-"*35)
       match ch:
          case 1:
            answer = input("Your answer: ").strip().lower()
          case 2:
             if gold >= 10:
                gold -= 10
                print()
                print("💰 10 Gold spent.")
                print()
                print("💡 Hint:")
                print("it never comes back")
                print()

                answer = input("Your answer: ").strip().lower()

             else:
                print()
                print("❌ You don't have enough Gold.")
                print("Try solving it without a hint.")
                print()
                answer = input("Your answer: ").strip().lower()


          case _:
             print()
             print("❌ Invalid choice.")
             print("TRY AGAIN🥱🥱🥱")
             continue

       if answer == "time" or answer == "TIME":
            print()
            print()
            print("~"*30)
            print()
            print("✨ Correct!")
            print("A hidden compartment slowly opens.")
            print()
            print("🔮 You obtained the Magic Stone!")
            print()
            print("🎒 Inventory Updated!")
            magicstone = True
            print("~"*30)
            break
       else:
          hp-=20
          print("Wrong answers!")
          print(f"❤️ Health: {hp}")
          print()
       if hp <= 0:
            print("☠️ You have fallen...")
            print()
            print("The Sanctum claims another soul.")
            print()
            print("GAME OVER")
            game_over = True
            break
#to get out of loop
    if game_over:
        break 

    #room3------------------------------->
    input("\nPress ENTER to continue...")
    print()
    print("\n" + "═"*40 + "\n")
    print("🚪 Another stone door opens.")
    
    input("\nPress ENTER to continue...")
    print("~"*20)
    print("Choose wisely...")
    print()
    print("1. 📦 Left Chest")
    print("2. 📦 Middle Chest")
    print("3. 📦 Right Chest")
    print("~"*20)
    print()
  
    while True:
       chest = int(input(" choose a chest:"))
    #    chest = random.randint(1,3)
       match chest:
          case 1:
                gold += 50
                print("\n" + "═"*40 + "\n")
                print()
                print("📦 You open the Left Chest...")
                print()
                
                print("🪙 You found 50 Gold!")
                print()
                print(f"🪙 Gold: {gold}")
                print("\n" + "═"*40 + "\n")
                break   
          case 2:
                hp -= 20
                print("\n" + "═"*40 + "\n")
                print()
                print("📦 You open the Middle Chest...")
                
                print()
                print(f"❤️ Health: {hp}")
                print("\n" + "═"*40 + "\n")
                if hp <= 0:
                   print()
                   print("☠️ You have fallen...")
                   print("The Sanctum claims another soul.")
                   print()
                   print("-------------------GAME OVER----------------------")
                   game_over = True
                break
          case 3:
                torch = True
                print("\n" + "═"*40 + "\n")
                print()
                print("📦 You open the Right Chest...")
                print()
                print("🔥 You found a Torch!")
                print()
                print("🎒 Inventory Updated!")
                print("\n" + "═"*40 + "\n")
                break
          case _:

                print()
                print("❌ Invalid choice.")
                print("Try again.")
                print()
                continue
    if game_over:
        break 

    input("\nPress ENTER to continue...")
    print("~"*20)

    print()
    print("🚪 A massive stone gate slowly opens.")
    
    print()
    print("⚔️ The Guardian blocks your path.")
    print()
    print("~"*20)
    print("1. ⚔️ Fight")
    print("2. 💰 Bribe the Guardian (50 Gold)")
    print()

    while True:
        choice = int(input("Choose an option : "))
        match choice:
            case 1:
                print()
                print("⚔️ The battle begins...")
                print()
                damage = 0
                if sword:
                    damage = 20
                elif shield:
                    damage = 10
                elif knife:
                    damage = 25
                if magicstone:
                    print("🔮 The Magic Stone begins to glow.")
                    print("The Guardian weakens.")
                    damage -= 5
                    if damage < 0:
                        damage = 0

                hp -= damage
                print("\n" + "═"*40 + "\n")
                print("☠️ Guardian Defeated!")
                print()
                print("🔑 You obtained the Temple Key!")
                print()
                print("🎒 Inventory Updated!")
                temple_key = True
                print()
                print(f"❤️ Health: {hp}")
                print(f"🪙 Gold: {gold}")
                print("\n" + "═"*40 + "\n")

                if hp <= 0:
                    print("\n" + "═"*40 + "\n")
                    print()
                    print("☠️ You have fallen...")
                    print("The Sanctum claims another soul.")
                    print()
                    print("GAME OVER")
                    game_over=True
                    print("\n" + "═"*40 + "\n")
                break
            case 2:

                if gold >= 50:
                    gold -= 50
                    print()
                    print("The Guardian accepts your offer.")
                    print()
                    print("🪙 50 Gold spent.")
                    print()
                    print("🔑 You obtained the Temple Key!")
                    print()
                    
                    temple_key = True
                    print()
                    print(f"❤️ Health: {hp}")
                    print(f"🪙 Gold: {gold}")
                    break
                else:
                    print()
                    print('"You cannot buy your freedom."')
                    print()
                    print("The Guardian attacks!")

                    damage = 0

                    if sword:
                        damage = 15

                    elif shield:
                        damage = 8

                    elif knife:
                        damage = 20

                    if magicstone:
                        print()
                        print("🔮 The Magic Stone begins to glow.")
                        print("The Guardian weakens.")
                        damage -= 5

                        if damage < 0:
                            damage = 0

                    hp -= damage
                    print("\n" + "═"*40 + "\n")
                    print()
                    print("☠️ Guardian Defeated!")
                    print()
                    print("🔑 You obtained the Temple Key!")
                    print()
                    print("🎒 Inventory Updated!")

                    temple_key = True

                    print()
                    print(f"❤️ Health: {hp}")
                    print(f"🪙 Gold: {gold}")
                    print("\n" + "═"*40 + "\n")

                    if hp <= 0:
                        print("\n" + "═"*40 + "\n")
                        print()
                        print("☠️ You have fallen...")
                        print("The Sanctum claims another soul.")
                        print()
                        print("GAME OVER")
                        print("\n" + "═"*40 + "\n")
                    break

            case _:

                print()
                print("❌ Invalid choice.")
                print("Try again.")
                print()
    print()
    print("════════════════════════════════════════════")
    print("         🏆 LEVEL 1 COMPLETED 🏆")
    print("════════════════════════════════════════════")
    print()


    if game_over:
        choice=input('Play again? (y/n): ').strip().lower()
        if choice=='y':
           print("press enter to continue..")
        else:
           break

    input("press enter to continue")
    #next level-------------------->
    print()
    print("════════ PLAYER STATUS ════════")
    print(f"❤️ Health : {hp}")
    print(f"🪙 Gold   : {gold}")

    print("🎒 Inventory")

    if sword:
        print("🗡️ Rusty Sword")

    if shield:
        print("🛡️ Wooden Shield")

    if knife:
        print("🔪 Small Knife")

    if magicstone:
        print("🔮 Magic Stone")

    if torch:
        print("🔥 Torch")

    if temple_key:
        print("🔑 Temple Key")

    print("═══════════════════════════════")
    print()
    a= input("wanna go to level 2(y/n)")
    if a=="y":
        print("welcome to the next level")
    else:
        break
    print()
    print("*"*30)
    print("        LEVEL 2        ")
    print("*"*30)
    print()
    print("🚪 The Temple Key unlocks the ancient gate.")
    
    input("press enter once")

    print("~"*30)
    print("You enter a maze.")
    print("Goal: Find the exit.")
    print("")
    
    while True:

       print("[ Entrance ]")
       print("1. ⬅️ Left")
       print("2. ➡️ Right")
       print("3. ⬆️ Straight")

       first = int(input("Choose your path: "))

       match first:

           case 1 | 2:

            hp -= 10
            print("\n❌ Dead End!")
            print(f"❤️ Health: {hp}")

            if hp <= 0:
                print("\n☠️ GAME OVER")
                game_over = True
                break
            print("====================================")
            print("🌫️ You lose your sense of direction...\n")
            print("====================================")
            continue

           case 3:

            print("\n✅ Correct!\n")

           case _:

            print("\n❌ Invalid choice.\n")
            continue

       print("[ Second Turn ]")
       print("1. ⬅️ Left")
       print("2. ➡️ Right")
       print("3. ⬆️ Straight")

       second = int(input("Choose your path: "))

       if second == 1:

           print("\n🎉 You escaped the maze!")
           break

       elif second in (2, 3):

           hp -= 10

           print("\n❌ Dead End!")
           print(f"❤️ Health: {hp}")

       if hp <= 0:
            print("\n☠️ GAME OVER")
            game_over = True
            break
       else:
          print("====================================")
          print("🌫️ You lose your sense of direction...\n")
          print("====================================")
    if game_over:
        break 

    print("~" * 30)
    print("⏳ THE CLOSING GATE")
    print("~" * 30)
    print()

    print("⚠️ The ancient gate begins to close!")
    print("⏳ You have 8 seconds to escape.")
    print()

    print("1. 🏃 Dash Forward")
    print("2. 🤸 Roll Under")
    print("3. 🛡️ Block the Gate")
    print()

    start = time.time()

    choice = int(input("Choose quickly (1-3): "))

    end = time.time()

    elapsed = end - start

    print()

    if elapsed > 8:

        hp -= 20

        print("⏳ Too Slow!")
        print("💥 The gate slams shut!")
        print(f"❤️ Health: {hp}")

        if hp <= 0:
            print()
            print("☠️ GAME OVER")
            game_over = True

    else:

        match choice:

            case 1:

                hp -= 10

                print("🏃 You dash forward...")
                print("❌ A falling rock hits you!")
                print(f"❤️ Health: {hp}")

            case 2:

                print("🤸 You roll under the gate just in time!")
                print("✅ You made it safely!")

            case 3:

                hp -= 15

                print("🛡️ You try to hold the gate...")
                print("💥 It crushes your shield!")
                print(f"❤️ Health: {hp}")

            case _:

                print("❌ Invalid choice.")
    if game_over:
        break
    input("\nPress ENTER to continue...")

    print()
    print("~" * 30)
    print("🌑 THE DARK HALL")
    print("~" * 30)
    print()
    print("You cannot see anything.")
    print()

    if torch:

        print("🔥 You light your Torch.")
        print()
        
        print("You safely cross the hall.")

    else:

     hp -= 10

     print("You walk blindly...")
     print()
     print("💥 You trip over broken stones!")
     print()
     print(f"❤️ Health: {hp}")

    
     if hp <= 0:
         print("\n" + "═"*40 + "\n")
         print()
         print("☠️ You have fallen...")
         print("The Sanctum claims another soul.")
         game_over = True
         print()
         print("-------------------GAME OVER-----------------")
         print("\n" + "═"*40 + "\n")
     break

    if game_over:
      break
    input("\nPress ENTER to continue...")

    print()
    print("~" * 35)
    print("      👤 SHADOW BEAST")
    print("~" * 35)
    print()

    print("A shadow rises from the darkness.")
    
    print()
    print("1. ⚔️ Attack")
    print("2. 🔥 Shine Torch")
    print("3. 🏃 Run")
    print()

    while True:

        beast = int(input("Choose your action: "))

        match beast:

            case 1:

                hp -= 10

                print()
                print("⚔️ You charge forward!")
                   
                print()
                print("☠️ Shadow Beast Defeated!")
                print(f"❤️ Health: {hp}")

                if hp <= 0:
                    print("*"*30)
                    print("*"," "*28,"*")
                    print("☠️ GAME OVER")
                    print("*"," "*28,"*")
                    game_over = True

                break

            case 2:

                if torch:

                    print()
                    print("🔥 You raise the Torch.")
                    print()
                    print("✨ The Shadow Beast disappears!")
    
                else:

                    hp -= 15

                    print()
                    print("Nothing happens...")
                    print()
                    print("The beast attacks!")
                    print(f"❤️ Health: {hp}")
    
                    if hp <= 0:
                       print("*"*30)
                       print("*"," "*28,"*")
                       print("☠️ GAME OVER")
                       print("*"," "*28,"*")
                       game_over = True

                break

            case 3:

                hp -= 20

                print()
                print("🏃 You escape...")
                print()
                if hp<0:
                  hp = 0
                  print(f"❤️ Health: {hp}")

                if hp <= 0:
                    print()
                    print("☠️ GAME OVER")
                    game_over = True

                break
    
        # case _:

        #         print()
        #         print("❌ Invalid choice.")
    if game_over:
        choice = input("Play again? (y/n): ").lower()

        if choice == "y":
           continue

        else:
           break
    else:
      print()
      print("════════════════════════════════════════════")
      print("         🏆 LEVEL 2 COMPLETED 🏆")
      print("════════════════════════════════════════════")
      print()
      print("🎉 CONGRATULATIONS!")
      print("You escaped the Sealed Sanctum.")
      print()

      choice = input("Play again? (y/n): ").strip().lower()

      if choice == "y":
        continue
      else:
        break
