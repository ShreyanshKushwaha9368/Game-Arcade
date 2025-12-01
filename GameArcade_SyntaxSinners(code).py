#--coding:utf-8--
from colorama import Fore,Style,init
import emoji
import sys
import time
import random
from pyfiglet import figlet_format

init(autoreset=True)  

# ===================================================== MAIN MENU ===============================================================
while True:
    print("\n" + Fore.YELLOW + "═" * 120)
    print("\n")
    print(Fore.CYAN + Style.BRIGHT + "🎮  WELCOME TO GAME ARCADE ZONE  🎮")
    print("\n")
    print(Fore.YELLOW + "═" * 120)
    print(Fore.MAGENTA + "1️⃣    Start YOUR JOURNEY TO THIS GAME ZONE")
    print(Fore.GREEN + "2️⃣    LETS GIVE YOU THE INSTRUCTIIONS")
    print(Fore.LIGHTBLUE_EX + "3️⃣   ABOUT PLAYER")
    print(Fore.RED + "4️⃣    EXIT GAME ZONE")
    print(Fore.YELLOW + "═" * 120)
    print("\n")
    choice = input(Fore.CYAN + "👉 ENTER WHAT YOU CHOOSE(1-4): ").strip()
    print("\n")
    if choice == "1":
        print(Fore.GREEN + "\n🚀 ENTERING GAME ZONE!\n")
        time.sleep(1)
        break  

    elif choice == "2":
        print(Fore.YELLOW + "\n📜 INSTRUCTIONS:")
        print("\n")
        print(Fore.CYAN + "🎯 PLAY FUN GAMES AND ENTER CHOICE.")
        print("💎 EACH RIGHT CHOICE GIVE REWARD.")
        print("🏆 COLLECT COINS TO UNLOCK GREAT ACHIEVEMENT!")
        print(Fore.YELLOW + "═" * 120)

    elif choice == "3":
        print(Fore.MAGENTA + "\n🎮 ABOUT PLAYER :")
        print("\n")
        print("✨ CREATED FOR SINGLE PLAYER EXPERIENCE.")
        print("💫 ENJOY THEMED GAME ZONE WITH FUN VISUALS !")
        print("🔥 NO BACKEND NEEDE PURE FUN!")
        print(Fore.YELLOW + "═" * 120)

    elif choice == "4":
        print(Fore.RED + "\n👋 Exiting GAME ARCADE ........... VISIT AGAIN! 💫")
        sys.exit()

    else:
        print(Fore.RED + "❌ INVALID CHOICE TRY AGAIN.")

#=======================================================PLAYER PROFILE===========================================================

player_name=input("ENTER THE NAME OF THE PLAYER 🎮 ").strip().title()
player_coins=0
player_games=0
scoreboard=[]
game_score=[]

print("\n" + Fore.CYAN + "★" * 120)
print(Fore.MAGENTA + f"👤 PLAYER PROFILE LOADED: {player_name}")
print(Fore.YELLOW + "🏅 STATUS: Rookie Gamer | 🎮 READY TO PLAY!")
print(Fore.CYAN + "★" * 120 + "\n")
time.sleep(1)



emoijis = ["😀", "🎉", "🔥", "🚀", "🥳", "💫"]
print(
    Style.BRIGHT+
    Fore.CYAN + "🎮 G " +
    Fore.MAGENTA + "A " +
    Fore.YELLOW + "M " +
    Fore.GREEN + "E " +
    Fore.RED + "Z " +
    Fore.BLUE + "O " +
    Fore.CYAN + "N " +
    Fore.MAGENTA + "E 🎯" +
    Style.RESET_ALL
)



time.sleep(0.5)

print("\n")

print("\n")

print("\n")



def type_effect(text, delay=0.05):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    print()

type_effect("✨ Welcome to the Ultimate Fun Arena! 🎮", 0.06)
time.sleep(1)

print("\n")


print("\n")



text = "🎮 WELCOME TO THE GAME ZONE ARCADE WE WELCOME U HERE  🎯"
colors = [Fore.CYAN, Fore.MAGENTA, Fore.YELLOW, Fore.GREEN, Fore.RED, Fore.BLUE]

for color in colors * 2:
    sys.stdout.write("\r" + color + Style.BRIGHT + text + Style.RESET_ALL)
    sys.stdout.flush()
    time.sleep(0.2)
print()


print("\n")


print("\n")


print("🎰 LOADING   GAME  ZONE  FOR  YOU  : ", end="")
for i in range(10):
    sys.stdout.write("▓")
    sys.stdout.flush()
    time.sleep(0.15)
print(" 100% Ready! 🚀\n")
time.sleep(0.5)

print("\n")
print("\n")

print( 
      Style.BRIGHT +
      Fore.CYAN + "✨🎮✨  " +
      Fore.MAGENTA + "W E L C O M E   " +
      Fore.YELLOW + "  T O  " +
      Fore.GREEN + "  T H E " +
      Fore.CYAN + "   W O R L D" +
      Fore.BLUE+"   O F "+
      Fore.LIGHTBLUE_EX+"   G A M E S ✨🎮✨"+
      Style.RESET_ALL)

print("\n")
print("\n")


text = "🎮 LET YOUR ADVENTURE GET STARTED 🎯"
colors = [Fore.CYAN, Fore.MAGENTA, Fore.YELLOW, Fore.GREEN, Fore.RED, Fore.BLUE]

for color in colors * 2:
    sys.stdout.write("\r" + color + Style.BRIGHT + text + Style.RESET_ALL)
    sys.stdout.flush()
    time.sleep(0.2)

print()
print("\n")
print("\n")

print(Fore.CYAN + Style.BRIGHT + figlet_format("GAME ZONE ARCADE", font="slant"))


print("\n")


print(Fore.MAGENTA + "✨🎮 WELCOME TO THE ULTIMATE GAMING ZONE 🎮✨\n")

print("\n")
print("\n")

print(Fore.YELLOW +       "╔════════════════════════════╗")


print("║     🎮 GAME ZONE MENU 🎮   ║")


print("      ╚════════════════════════════╝" + Style.RESET_ALL)

print(f"\n WELCOME {player_name}! LETS START YOUR ARCADE ADVENTURE ")
print("\n")

print(Fore.YELLOW + "AVAILABLE GAMES ARE")
print(Fore.CYAN + "1️⃣  HAUNTED HOUSE 👻")
print(Fore.GREEN + "2️⃣  TREASURE HUNT 💰")
print(Fore.BLUE + "3️⃣  GUESS THE SECRET NUMBER 🔢")
print(Fore.LIGHTBLUE_EX + "4️⃣  MATH MAYHEM 🧮")
print(Fore.MAGENTA + "5️⃣  GUESS THE WORD FROM EMOJIS 🎯\n")

print("\n")

print(Fore.YELLOW + "💥 COMBO OFFERS 💥")
print("\n")
print(Fore.GREEN + "A️⃣ ANY 2 OR MORE GAMES → 10% OFF")
print(Fore.MAGENTA + "B️⃣ ANY 3 OR MORE GAMES → 30% OFF")

price_per_game=50
gst=20
a=b=0  #a = total games and b = total score
print("\n")
game=int(input(Fore.CYAN + "🎮 ENTER NUMBER OF GAMES YOU WANNA PLAY (1-5):"))

if game<1 or game>5:
    print(Fore.RED + " ❌NOT A VALID CHOICE! PLEASE TRY AGAIN ")
    print(" SORRY FROM OUR SIDE")

else:
    for i in range (game):
        print(f" \n  GAME NUMBER {i+1}")


        print("\n")
        
        
        print(Fore.YELLOW + f"\n🕹️ THE SELECTED GAME NUMBER {i+1}")


        print(Fore.CYAN + "1️⃣  HAUNTED HOUSE 👻")

        print(Fore.GREEN + "2️⃣  TREASURE HUNT 💰")
    
        print(Fore.LIGHTRED_EX + "3️⃣  GUESS THE SECRET NUMBER 🔢")
        
        print(Fore.LIGHTBLUE_EX + "4️⃣  MATH MAYHEM 🧮")
    
        print(Fore.GREEN +"5️⃣  GUESS THE WORD FROM EMOJIS 🎯")

        
        print("\n")
        choice=int(input(Fore.YELLOW + "\n👉 ENTER YOUR CHOICE (1-5): "))
        

        print("\n")
        
        
        #  =================== GAME - 1 ESCAPE THE HAUNTED HOUSE  ==========================
        if choice == 1:
             


            type_effect("SO U CHOOSE ESCAPIG THE HAUNTED HOUSE ", 0.06)
            time.sleep(1)
            print("\n")
            
            print(Fore.LIGHTRED_EX + "\n🏚️ YOU ARE TRAPPED INSIDE A HAUNTED HOUSE...")
            print("\n")
            print("\n")

            print(Fore.GREEN +"😱 Two doors appear — one LEFT, one RIGHT!")

            print(Fore.MAGENTA+"WHICH ONE WILL U SELECT")

            print(Fore.GREEN +"LEFT LEADS TO A SAFETY HOUSE")

            print(Fore.YELLOW + "RIGHT LEADS TO THE MOST HAUNTED ROOM")

            print(Fore.CYAN +"CHOICE IS ALL YOUR")
            
            
            print("\n")
            
           
            door=input("WHICH DOOR TO CHOOSE LEFT OR RIGHT").lower()
            
            if door=='left':
                
                b=b+10
                player_coins+=10
                player_games+=1
                game_score.append(10)
                
                print(Fore.GREEN + "🎉 You escaped safely! +10 points") 
                
            else:
                
                print(Fore.RED + "👻 The ghost caught you! 💀")
                
            a=a+1
            
            print("\n")
            print(Fore.CYAN + "✅ HEYYYY YOU COMPLETED THE GAME SUCCESSFULLY")
            print(Fore.YELLOW + f"💰 Coins Collected So Far: {player_coins}")
            print(Fore.CYAN + f"🎮 Games Completed: {player_games}/{a}")
            print(Fore.GREEN + f"📊 Current Total Score: {b}\n")
            print(Fore.MAGENTA + "━" * 60)
            
            
        #============================GAME-2 TREASURE HUNT ====================================
        
        elif choice == 2:
            

            type_effect("GREAT CHOICE TREASURE HUNT", 0.06)
            time.sleep(1)
            print("\n")
            print("\n")
            print(Fore.YELLOW + "\n YOU ARE PROVIDED WITH 3 TREASURE BOXES WITH YOU")
            print("\n")

            print("🏆ONLY ONE BOX HAS REASURE OTHERS ARE EMPTY")

            print("SELECT A FOR BOX 1")

            print("SELECT B FOR BOX 2")

            print("SELECT C FOR BOX 3")
            
            print("\n")
            box=input("WHICH BOX DO YOU SELECT").lower()
            
            
            if box == "c":
                
                print(Fore.GREEN + " 💎 YEAHHHHH U FOUND THE TREASURE +20 POINTS")
                
                b=b+20
                player_coins+=20
                player_games+=1 
                game_score.append(20)
                
            else:
                
                print(Fore.GREEN + " 📦  EMPTY BOX FOUND BETTER LUCK NEXT TIME BUDDY")
            
            
            a=a+1
        
            print("\n")
            print(Fore.CYAN + "✅ CONGRATULATONS  THE SECOND GAME IS ALSO COMPLETED")
            print(Fore.YELLOW + f"💰 Coins Collected So Far: {player_coins}")
            print(Fore.CYAN + f"🎮 Games Completed: {player_games}/{a}")
            print(Fore.GREEN + f"📊 Current Total Score: {b}\n")
            print(Fore.MAGENTA + "━" * 60)
            
        #===============================GAME - 3 GUESS THE SECRET NUMBER==========================
        
        
        elif choice == 3:


            type_effect("LETS TEST YOUR SKILLS WITH GUESS THE NUMBERS", 0.06)
            time.sleep(1)
                        
            print("\n")            
            print("\n")
    
            
            print(Fore.LIGHTBLUE_EX +"\n🔢  GUESS THE NUMBER BETWEEN 1 TO 5")
            print("\n")

            print("LET ME GRANT U A WISH")

            print("OHHH LETS PRIOVIDE U A HINT")

            print("ITS THE NUMBER OF VOWEL IN THE APPLE")

            print("EASY PEASY LEMON SQUEEZE")
            
            print("\n")

            guess=int(input("AHH LETS SEE WHAT U HAVE GO"))

            if guess==3:
                
                
                print(Fore.GREEN +"🎯  AWESOME THE CORRECT ANSWER IS 3 [A,A,E] + 30  POINTS")
                
                b=b+30
                player_coins+=30
                player_games+=1 
                game_score.append(30)
            
            elif guess==2:
                
                
                print(Fore.YELLOW +" VERY CLOSE")
                
            else:
                
                
                print(Fore.RED +" ❌ SORRY BUDDY CORRECT ANSWER IS 3 ")
            
            
            a=a+1
            
            print("\n")
            print(Fore.CYAN + " ✅  EXCELLENT THE THIRD GAME IS ALSO COMPLETED")
            print(Fore.YELLOW + f"💰 Coins Collected So Far: {player_coins}")
            print(Fore.CYAN + f"🎮 Games Completed: {player_games}/{a}")
            print(Fore.GREEN + f"📊 Current Total Score: {b}\n")
            print(Fore.MAGENTA + "━" * 60)
        
        
        #=============================GAME - 4 MATH MAHYEM================================
        
        
        elif choice==4:
            
            

            type_effect("NICE PICK MATH MAHYEM", 0.06)
            time.sleep(1)
            
            print("\n")
            print("\n")


            print( Fore.MAGENTA + "\n 🧮 LETS TEST U BY GVING A MATHS PUZZLE")

            print("SOLVE THIS QUICKLY : ")

            print("15+25 * 2")

            print("LETS SEEE HOW SHARP YOUR BRAIN IS ")
            
            
            print("\n")
            ans=int(input("ENTER YOU ANSWER PLEASE"))
            
            
            if ans==65:
                
                
                print(Fore.GREEN + "BRILLIANT CORRECT +40 POINTS")
                
                
                b=b+40
                player_coins+=40
                player_games+=1 
                game_score.append(40)
                
                
                
            else:
                
                print(Fore.RED + "😢 AHHH WRONG ANSWER NO POINTS")
                
            
            a=a+1
            print("\n")
            print("\n")
            print(Fore.CYAN + "✅ BRAVO ONE MORE GAME IS COMPLETED")
            print(Fore.YELLOW + f"💰 Coins Collected So Far: {player_coins}")
            print(Fore.CYAN + f"🎮 Games Completed: {player_games}/{a}")
            print(Fore.GREEN + f"📊 Current Total Score: {b}\n")
            print(Fore.MAGENTA + "━" * 60)
        
        
        
        #================================GAME - 5 GUESS THE WORD FROM EMOJIS ==============================
        
        elif choice == 5:


            type_effect("OHHH CHOOSE GUESS THE WORD FROM EMOJIS ", 0.06)
            time.sleep(1)
            
            print("\n")

            print(Fore.LIGHTYELLOW_EX + "\n🎯 GUESS THE WORD FROM EMOJIS!")
            
            print("🧠 ➕ 🎯 = ?")
            print("\n")
            word =input("LET ME SEEE YOUR GUESS").lower()
            
            if word=="target":
                
                print(Fore.GREEN +"🏆 EXCELLENT YOU ARE CORRECT + 50 POINT")
            
                b=b+50
                player_coins+=50
                player_games+=1 
                game_score.append(50)

            else:
                
                
                print(Fore.RED+" 😔 UNFORTUNATELY THE ANSWER IS TARGET")
            
            a=a+1
            print("\n")
            print(Fore.CYAN + "✅ BRILLANT COMPLETED THIS GAME TOOO")
            print(Fore.YELLOW + f"💰 Coins Collected So Far: {player_coins}")
            print(Fore.CYAN + f"🎮 Games Completed: {player_games}/{a}")
            print(Fore.GREEN + f"📊 Current Total Score: {b}\n")
            print(Fore.MAGENTA + "━" * 60)
    
    print("".join(random.choices(emoijis, k=20)))
    
print("\n") 
print("\n")       
print(Fore.LIGHTMAGENTA_EX+"💡 COMBO AND BILLING SECTION")
        
total_cost= a * price_per_game
        
        
if a==2:
            
    discount=total_cost*0.10
            
elif a==3:
    discount=total_cost*0.30
            
else:
            
    discount=0
    print("\n")       
    print(Fore.RED+"SINCE NO COMBO OFFER IS THEIR SO NOO DISCOUNT")
        
subtotal=total_cost-discount
        
gst_ammount=subtotal*gst/100
        
final_ammount= subtotal+gst_ammount
        
        
        
print("\n====================================================================================================================")
        
print("\n")
print("\n")       
print("BILL SUMMARY")
        
        
#======================================== FINAL SCREEN =============================================
print(Fore.MAGENTA + "\n" + "="*120)

print(Fore.CYAN + figlet_format("RESULT", font="digital"))

print(Fore.MAGENTA + "="*120)

print(Fore.LIGHTCYAN_EX + f"🎮 TOTAL GAMES PLAYED: {a}")

print(Fore.LIGHTGREEN_EX + f"🏅 TOTAL SCORE: {b}")

print(Fore.YELLOW + f"💰 GAME COST: ₹{price_per_game} × {a} = ₹{total_cost}")

print(Fore.LIGHTMAGENTA_EX + f"🎁 DISCOUNT APPLIED: ₹{discount:.2f}")

print(Fore.CYAN + f"🧾 GST (20%): ₹{gst_ammount:.2f}")

print(Fore.LIGHTWHITE_EX + f"💸 FINAL AMOUNT TO PAY: ₹{final_ammount:.2f}")




print(Fore.MAGENTA + "="*120)

print("\n")
print("\n")
print("\n")

print("\n" + Fore.CYAN + "📈 PERFORMANCE OVERVIEW\n" + Style.RESET_ALL)

if not game_score:
    print("No games played yet!")
else:
    for i, s in enumerate(game_score, 1):
        bar = "█" * (s // 5)
        print(f"Game {i}: {bar} {s} pts")

print("\n" + Fore.MAGENTA + "━" * 120 + Style.RESET_ALL)

#==========================================================SCOREBOARD============================================================

print("\n" + "★" * 120)
print("💥✨ W E L C O M E   T O   T H E   F I N A L   R E S U L T S ✨💥")
print("★" * 120)

print("\n╔══════════════════════════════════╗")
print("║        🏆 FINAL SCOREBOARD 🏆        ║")
print("╚══════════════════════════════════╝")

# ======================================================Display Player Summary==================================================
print(f"\n🎮 Player Name : {player_name}")
print(f"🎯 Games Played: {player_games}")
print(f"💰 Total Coins : {player_coins}")

#====================================================== Rank based on coins======================================================
if player_coins >= 150:
    rank = "🌟 LEGEND GAMER 🌟"
elif player_coins >= 100:
    rank = "🔥 PRO PLAYER 🔥"
elif player_coins >= 50:
    rank = "💪 CASUAL CHAMP 💪"
else:
    rank = "🎮 NEWBIE EXPLORER 🎮"

print(f"🏅 Your Rank   : {rank}")

print("\n" + "═" * 120)
print("🏁 THANKS FOR PLAYING AT GAME ZONE ARCADE 🕹️")
print("✨ COME BACK SOON FOR MORE FUN ✨")
print("═" * 120)


print("\n")

print(Fore.CYAN + "🏆 FINAL SCOREBOARD 🏆" + Style.RESET_ALL)
print(f"💰 You now have {player_coins} coins in total!\n")



print(Fore.GREEN + "\n🎆 THANK YOU FOR VISITING GAME ZONE ARCADE 🎆")

print("\n")
print("\n")
print(Fore.YELLOW + "🏆 COME BACK FOR MORE FUN GAMES! 🕹️")
print("\n")
print("\n")
print("\n" + Fore.YELLOW + "═" * 120)
print(Fore.MAGENTA + "🏆 GRAND PERFORMANCE SUMMARY 🏆")
print(Fore.YELLOW + "═" * 120)
print(f"🎮 Player: {player_name}")
print(f"🎯 Total Games: {player_games}")
print(f"💰 Total Coins: {player_coins}")
print(f"🔥 Final Score: {b}")
print(Fore.CYAN + "💎 Achievements Unlocked:")
if player_coins >= 100:
    print("🥇 Pro Gamer Badge")
if a >= 3:
    print("🎖️ Arcade Explorer Medal")
if b >= 120:
    print("🏆 Sharp Thinker Trophy")
print(Fore.YELLOW + "═" * 120 + "\n")


#======================================================= 💳 Player Card Summary===============================================
print("\n" + "="*120)
print("         🎮 PLAYER CARD 🎮")
print("="*120)
print(f"👤 Name: {player_name}")
print(f"💰 Coins: {player_coins}")
print(f"📈 Score: {sum(game_score)}")
print(f"🏆 Rank: {'Pro Gamer' if sum(game_score) >= 80 else 'Rookie'}")
print("="*120)
print("="*120)

#================================================= 🧩 Hidden Easter Egg==========================================================
if sum(game_score) == 100:
    print("\n🎉 SECRET UNLOCKED: 'PERFECT RUN! YOU’RE A LEGEND!' 🏆")


for i in range(3):
    print(Fore.LIGHTMAGENTA_EX + emoji.emojize("🏁 THANKS FOR PLAYING 🎮") + "." * i)

    time.sleep(0.5)

print("\n")



#============================================== 🌟 Player Journey & Dynamic Ending 🌟===========================================


print("\n" + "="*120)
print("🎮 PLAYER JOURNEY SUMMARY 🎮".center(60))
print("="*120)
print("\n")
player_name = input("\nEnter your name again to view your journey summary: ")
print("\n")
print(f"\n👤 PLAYER: {player_name}")
print("\n")
print("🕹️ Games Played: 5")
print("\n")
print("🏆 Achievements Earned:")
print("   🥇 Fast Thinker")
print("   🎯 Accuracy Champ")
print("   💡 Smart Mover")
print("   ⚡ Quick Reflex")
print("   💥 Bonus Collector")

print("\n📊 Performance Graph:")
bars = ["▰▰▰▰▰▰▰▰▰▰", "▰▰▰▰▰▰▰▰", "▰▰▰▰▰▰▰", "▰▰▰▰▰", "▰▰▰▰▰▰▰▰▰"]
titles = ["Speed", "Focus", "Memory", "Logic", "Accuracy"]

for i in range(len(titles)):
    print(f"{titles[i]:<10} | {bars[i]}")

print("\n💰 Coins Collected: 450")
print("⭐ Total Score: 975")

print("\n📖 Player Progress Summary:")
print(f"{player_name} has successfully completed 5 fun challenges, ")
print("unlocked 4 achievements, and reached the Silver Player tier!")


type_effect("✨ A GREAT SUPRISE IS WAITING FOR YOU HERE BUDDY 🎮", 0.06)
time.sleep(1)
print("\n")


print("\033[94m" + "\n" + "═" * 80)
print(" " * 20 + "🎬 THE LEGEND CONTINUES... 🎬")
print("═" * 80 + "\033[0m")

print("\033[96mA HUAH SPRED ACCROSS THE GAME ZONE ARENA  ...")
print("YOUR NAME IN IS THE WALL OF ARCADE.\033[0m")
print()

print("\033[93m╭────────────────────────────────────────────╮")
print("│           🌟 SECRET LEGACY UNLOCKED 🌟           │")
print("╰────────────────────────────────────────────╯\033[0m")
print()

print("\033[92m✨ MODE UNLOCKED : ARCANE PLAYER PROTOCOL")
print("🗝️  TITLE        : KEEPER OF ARCADE FLAME")
print("💠 REWARD        : +300 CRYSTAL ")
print("⚡ RANK UPGRADE  : PRESTIEGE RANK . I\033[0m")
print()

print("\033[95m───────────────────────────────────────────────")
print("        🏁  YOU HAVE COMPLETED THE ULTIMATE RUN  🏁")
print("───────────────────────────────────────────────\033[0m")
print()
print("YOUR JOURNEY IS LEGENDERY.\033[0m")

print("\033[93m╓────────────────────────────────────────────╖")
print("║           🎮 PLAYER LEGACY SUMMARY 🎮           ║")
print("╙────────────────────────────────────────────╜\033[0m")

print(f"\033[96m• Player Name        : {player_name}")
print(f"• Total Games Played : {player_games}")
print(f"• Coins Collected    : {player_coins + 300}")
print(f"• Rank Achieved      : {'LEGENDARY GAMER' if player_coins >= 150 else 'PRO CHAMPION'}")
print("• Mystery Reward     : 🎁 'Infinity Emblem' Unlocked\033[0m")
print()

print("\033[95m╔════════════════════════════════════════════╗")
print("║         🌈 JOURNEY TIMELINE SUMMARY 🌈          ║")
print("╚════════════════════════════════════════════╝\033[0m")
print("\033[94m🎮 Level 1 → ENTERED THE ARENA")
print("🔥 Level 2 → FIRST VICTORY ACHIEVED")
print("💎 Level 3 → BONUS STREAK STARTED")
print("🏆 Level 4 → PRO ZONE CLEARED")
print("👑 Level 5 → SECRET LEGEACY UNLOCKED\033[0m")
print()

print("\033[92m╔════════════════════════════════════════════╗")
print("║            🧠 ACHIEVEMENTS UNLOCKED            ║")
print("╚════════════════════════════════════════════╝\033[0m")
print("\033[96m🥇 Speed Solver  → Finished a game under 15 sec")
print("💎 Collector     → Collected over 200 coins")
print("🎯 Precisionist  → Won without a single miss")
print("🏆 Eternal Gamer → Completed all levels flawlessly\033[0m")
print()

print("\033[93m───────────────────────────────────────────────")
print("💬 FINAL MESSAGE:")
print(f"  \"{player_name}, your name now glows in the memory core of the Game Zone.\"")
print("  \"Every neon pulse remembers your journey.\"")
print("───────────────────────────────────────────────\033[0m")
print()

print("\033[95m✨ A flash of light fills the arena...")
print("🌀 The machines power down... only your name shines bright.\033[0m")
print()

print("\033[94m╔════════════════════════════════════════════╗")
print("║       🎮  GAME ZONE: LEGENDS NEVER DIE  🎮     ║")
print("╚════════════════════════════════════════════╝\033[0m")
print()

print("\033[91m🖤 THANK YOU FOR PLAYING. YOUR LEGEND BEGINS HERE. 🖤\033[0m")
print()
print("\033[90m═" * 80)
print("           END OF JOURNEY • GAME ZONE ARCADE 2025")
print("═" * 80 + "\033[0m")




print("\n🎉 Dynamic Ending:")
ending_messages = [
    "✨ You’ve proven yourself as a gaming legend!",
    "🚀 Next stop: GOLD Tier. Keep playing!",
    "🎯 Remember: Champions don’t stop here!",
    "🌈 Fun never ends — your story continues in the arcade!"
]

for msg in ending_messages:
    print(msg)

print("\n" + "="*120)
print("💫 Thank You for Playing the FUN ARENA 💫".center(60))
print("="*60)

print(Fore.YELLOW + "✨ SEE U SOON AT GAME ZONE ARCADE! ✨" + Style.RESET_ALL)
