
# -*- coding: utf-8 -*-
"""

  Program: CSC115 Lab Adventure 03 
 ------------------------------------------------------
  Date:
  
  Partners:
  Name 1: Matai D. Naqica
  Detailed Contributions: Designed and testetd the initial inputs where it asks the user for thier
  TempID and Sector Number. Designed and tested the while loops that involve the intersections
  as well as the loop that determines whethe the inputed directions are correct. Designed and 
  tested the successful closing narrative section.  

  Name 2: Ben Merkwan
  Detailed Contributions: 
   Upon attempting to add events in between each step, encountered issues with copy-pasting 
   30 lines of code on each of the 6 steps, so I reworked the 6 while loops for each steps into a
   single for loop 6x. Added closing sequence, loss counting, including the oxygen depletion and 
   success texts. added the 5 constants at part 1 as well.
   During bug fixing, discovered ID needed to be an int value, and discovered line 147 needed to be
    fixed in order to have two correct routes
      
  Tips:
    1. Read the entire Lab PDF so you understand what you need to do
    2. Be sure to use comments and follow our coding standards.
        * Not too many comments but enough to explain what you are doing.
    3. Imports and Constants at the top
    4. Use descriptive variable names
    5. Display any calculations with units
    6. Do not let any lines (code or comments) go past 99 characters wife
    8. Rerun the code and test all possible outcomes
    9. DO NOT copy/paste from websites or GenAI.  Do your own work and understand your code
    10. Don't forget to add your names and contributions
       Include details of who did what and why, not just "partner 1 did part 1"

      
"""
# ------------------ Part 1: Imports and Constants ----------------------------
# Imports.  Only import libraries if you are going to use them
import random
NAME = "Isaac Clarke"
ID = "52461516426"
LOSSNUM = 1
OXYGEN = 100
MYPATH = ""
# ------------------ Part 2: Introductory Narrative ----------------------------
# TODO: Display a short 3-5 sentence introduction
print("Its the first day of the second week of your internship at Halcyon Interstellar, and you")
print("are assigned with the role of monitoring the shuttle bay.")
print(f"You scan into the terminal to start your shift, and your data flashes by on the screen.\n")
print("~"*40)
print(f"| {NAME:<18}ID: {ID:^14} |")
print("~"*40)
print(f"\n\nSome time passes, and during your rounds alarms start to ring and the airlock doors")
print("slam shut. Your Q.U.A. module on your tablet opens automatically.")
print(f"\n{"Q.U.A":^88}")
print(f"{"_" * 88}")

print(f"\n{"Oh No!!":^88}\n")

print("Something happened in the ship and lockdown procedure is beginning! Your suit is")
print("currently supplying you backup oxygen, but it wont last forever.\n")
print("Gravity systems in the shuttle bay will soon be deactivated due to safety protocal.")
print("Quickly locate the air vents nearby, they will help you leave the hazardous shuttle bay.\n")
print("I do not have the maps for the vent systems, you will need to manually navigate them.")
print("If you get lost, I can lead you back to the entrance.\n")
print("If you fail to evacuate in time, you will die from suffocation. Good luck.\n")
print(f"{"_" * 88}")
input("Press ENTER To Continue")



# ------------------ Part 3: Ducting Maze ----------------------------
# TODO: Navigate the duct maze.  This is the bulk of the program
#       Must have at least one while and one for loop
#       Maze must be at least 6 intersections in the maze
#       Must have random encounters with steam pipe and maintenance bot

#Overfilled text in imbedded loops, turned into variable here so it can fit.
OxyTank = "It is mostly empty, however you can still make use of the what oxygen it has left"
print("\nYou remove the vent cover and enter the duct system, and it's like a maze.")
print("For each intersection, you can choose to go (L)eft, (S)traight, or (R)ight.")
#changed to for loop to help with formatting randint events
while True:
    for step in range(6):
        
        # This part asks the user for thier direction inputs
        # While loops check to make sure it's a valid user directional input
        while True:
            direc = input(f"\nFor move {step+1}, what direction would you like to go? (L, S, R) ")
            if direc.upper() == "S" or direc.upper() == "L" or direc.upper() == "R":
                MYPATH += direc.upper()
                break
            else:
                print("\nInvalid Direction Input - Please Try Again")
        #per step oxygen loss here
        OXYGEN = OXYGEN - 10
        print(f"{"~" * 88}\n")
        rand = random.randint(0,6)
        if rand == 1:
            #simple ID text check, failing results in -20 o2
            print("A malfunctioning security drone finds you, and exclaims:\n")
            print("=-"*44)
            print("ROGUE HUMAN LOCATED IN PROHIBITED SECTOR, MUST CHECK CLEARENCE")
            id_ans = int(input("WHAT IS YOUR IDENTIFICATION NUMBER?  :"))
            if id_ans == int(ID):
                print("SUBJECT HAS TEMPORARY CLEARANCE, MOVE ALONG QUICKLY.")
                print("=-"*44)
                print("\nThe drone zooms away, and you hurriedly continue moving forward\n")
            else:
                OXYGEN = OXYGEN - 20
                print("UNKNOWN IDENTIFICATION, INTRUDER DETECTED. COUNTERMEASURES ENGAGED.")
                print("=-"*44)
                print("\nThe drone begins jabbing at you with an electric prod, and successfully")
                print("manage to swat it away, sustaining minor damage to your oxygen levels.")
                print(f"Your oxygen dial now reads {OXYGEN}%.\n")
        elif rand == 6:
            print("You spot an extra oxygen cell laying on the bottom of the duct.")
            print(OxyTank)
            #range that leans toward small numbers, with low chance of higher o2 tank.
            OxyRange = [10, 10, 10, 10, 20, 20, 20, 30, 40]
            OxyPickup = int(random.choice(OxyRange))
            OXYGEN = OXYGEN + OxyPickup
            if OXYGEN > 100:
                OXYGEN = 100
                print("Your oxygen dial has returned to 100%.\n")
            else:
                print(f"Your oxygen dial now reads {OXYGEN}%.\n")
        elif rand == 5:
            #Minor oxygen loss event, to help balance out the higher values in rand==6
            OXYGEN = OXYGEN - 5
            print("You trip and on an abnormal bumb in the vent. Your oxygen valve momentarily")
            print("opens, leaking some air. You quickly close it and move on, losing some oxygen.")
            print(f"Your oxygen dial now reads {OXYGEN}%.\n")
        #Tihs is a routine check to see if Oxygen drops below 0, where the break sends it into the 
        #while loop, where another oxygen<=0 check is done to send it to the ending options.
        if OXYGEN <= 0:
            break
    if OXYGEN <= 0:
        break
    # Check the function to see if the right sequence is inputed (Sequence is RLSLRS or LRSRLS)
    # If correct, the loop breaks
    # If incorrect, the loop restarts
    if MYPATH == "RLSLRS" or MYPATH == "LRSRLS":
        break
    else:
        print("You think you should have been out of the vents by now, and feel completely lost.")
        print("You boot up Q.U.A., and quickly retrace your steps back to the vent entrance.\n")
        print(f"Your oxygen dial reads {OXYGEN}%, you know you need to hurry.")
        print("Hopefully, this is the final attempt at escape.\n")
        LOSSNUM += 1


# ------------------ Part 4: Closing Narrative ----------------------------
# TODO: Display one ending if you successfully navigate the maze
#       Display another if you run out of oxygen
#Not enough space lower down, text variable made to make it fit.
BarelyTxt ="Frankly its shocking you had the oxygen to make it. Im impressed by your perseverence."
#no oxygen ending, if the user makes it outside the loop with oxygen above 0, they get the good
#ending, since there are only breaks in oxygen<=0 and a successful route
if OXYGEN <= 0:
    print("\nYour oxygen dial hits the 0% mark. As this happens, your vision starts to blur, and")
    print("you get very lightheaded. As you try to shuffle forward, you collapse in the vent")
    print("\nAs consciousness slowly slips away, you can hear Q.U.A. speaking to itself.\n")
    print("--Unfortunate, the subject was not able to escape the scenario. Hopefully the")
    print("next one will be more promising.--\n\n")
    print(f"{'Everything fades to black...':^88}")
else:
    print("You see a light at the end of the vent, and realize you have found the exit.")
    print("Q.U.A. blinks back to life, saying:")
    print(f"{"_" * 88}\n")
    if LOSSNUM <= 2:
        print(f"Good work {NAME}, you have navigated out of the vents in only {LOSSNUM} attempts")
        print("I have never encountered an intern with such a good sense of direction!")
    else:
        print(f"Good work {NAME}, you have navigated out of the vents in {LOSSNUM} attempts")
        print(BarelyTxt)
    print("\n Locate the oxygen refueling station across the hall to wait out the lockdown safely")
    print(f"\n{"_" * 88}\n")
#Ending text for successful run

    print("You make it to the room and hook yourself up to the oxygen system, finally safe.\n")
    print("Eventually, the alarms cease and the stations natural oxygen systems are online.\n")
    print("You look out of the station window into the abyss of space, seeing the endless stars\n")
    print("You see a faint glow in the distance and you wonder what it is.\n")
