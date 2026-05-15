# -*- coding: utf-8 -*-
"""

  Program: CSC115 Lab Adventure 02 
 ----------------------------
  Date:

  Partner 1 Name: Ben Merkwan
  Partner 1 Contributions: Parts 1-2, signal degredation + half of beacon report

  Partner 2 Name: Matai Naqica
  Partner 2 Contributions:  drift angle, half of beacon report, closing narrative
   
      
      
  Tips:
    1. Read the entire Lab PDF so you understand what you need to do
    2. Be sure to use comments and follow our coding standards.
        * Not too many comments but enough to explain what you are doing.
        * There are some comments for you to follow but add your own
    3. Imports and Constants at the top
    4. Use descriptive variable names
    5. Display calculations with units
    6. Do not let any lines (code or comments) go past 99 characters wife
    7. Make sure your table output lines up
    8. Rerun the code and test the output with different input values before submitting
    9. DO NOT copy/paste from websites or GenAI.  Do your own work and understand your code
      
"""
# ------------------ Part 1: Imports and Constants ----------------------------

# TODO: Imports
import math


# TODO: Constants.  Make sure the variables are ALLCAPS

name = "Isaac Clarke"
company = "Halcyon Interstellar"
id = "52461516426"
beacon = "Kellion-08"

# ------------------ Part 2: Introductory Narrative ----------------------------

# TODO: Display a short 3-5 sentence introduction
print(f"Its your first day in your {company} internship, and your first assignment is")
print("to test a potentially faulty interstellar beacon, by measuring its drift angle and signal")
print("degradation.\n")
print("It being your first day, you have no idea how to actually do these measurements. You look")
print("around and find the nearest colleague, and ask them for help\n")
print("They respond:")
print("'You know you have the Q.U.A. AI system built into the computer at your desk, right? ask")
print("it what to do.'\n")
print("Feeling a bit foolish for not knowing, you go back to your desk and find the Q.U.A. icon")
print("to access the A.I. assistance, and ask it how to complete your task.\n")

print("________________________________________________________________________________________\n")
print(f"{"Welcome to Halycon Interstellar! I am H.I.'s Query Understanding Agent (Q.U.A).":^88}\n")
print(f"{f"Glad to see you have made it on board {name}! Now, about your query...":^88}")
print(f"{"All beacons are connected to a database where you can see all sorts of data.":^88}")
print(f"{"For this assignment, you will need to use the data regarding angle of alignment":^88}")
print(f"{"and signal strength.":^88}")
print(f"{"If you can give me the needed data, I can run calculations internally for you!":^88}\n")
print("_ "*44)
print("")
# ------------------ Part 3: Drift Angle ----------------------------

# TODO: Calculate drift angle and determine drift status
print(f"{"Q.U.A: Lets start with finding the drift angle:":^88}\n")
h_offs = float(input("Enter beacon horizontal offset (km) "))
v_offs = float(input("Enter beacon vertical offset (km) "))

if h_offs == 0:
    # When angle is undefined
    d_angle = -99999
    a_status = "\nHorizontal offset should never be measured as 0; data collection is unreliable."
    b_status = "Undefined"
    print(a_status)
else:
    # When angle is defined
    a_status = "\nOffset values are within limits"
    print(a_status)
    d_angle_r = math.atan(v_offs / h_offs)
    d_angle = math.degrees(d_angle_r)
    print(f"The measured angle is {d_angle:.2f} degrees")
    if d_angle < 10:
        # When angle < 10 degrees
        b_status = "Acceptable"
        print(" ")
        print(f"Angle is {b_status}")
    elif 10 <= d_angle <= 25:
        # When angle is between 10 and 25 degrees
        b_status = "Elevated"
        print(" ")
        print(f"Angle is {b_status}")
    else:
        # When angle > 25 degrees
        b_status = "Excessive"
        print(" ")
        print(f"Angle is {b_status}")
      
# ------------------ Part 4: Signal Degradation ----------------------------

# TODO: Calculate degradation and determine signal status
print("_ "*44)
print("")
print(f"{"Q.U.A: Now, lets work on the signal degredation:":^88}\n")
p_initial = float(input("What is the inital signal power (W)? "))
p_final = float(input("What is the final signal strength (W)? "))
print("")

#following variables are set due to code being too long for some elif print statements,
#since i want to center them to look nicer/stay consistent with Q.U.A.'s messages
undef_msg = "Initial Signal strength should never be measured as 0; data collection is unreliable."
lost_msg = "Signal completely lost; beacon likely destroyed. Exercise caution upon invesigation."
crit_msg = "Severe signal loss; likely indicates damage to beacon, immediate attention required."
error_msg = "Signal power should not be increasing during use; investigation on beacon advised."

# 0 in p_initial OR p_final causes error in log calculation, need a seperate response for p_final=0
#first know if 0 will exist in log (will cause error), else, calculate & run potential log statuses
#note: code tutorial had no response for when degredation is positive, so I made a new error msg
if p_initial == 0:
    sig_stat = "Undefined"
    sig_deg = int(-99999)
    print(f"{undef_msg:^88}")
elif p_final == 0:
    sig_stat = "Lost"
    sig_deg = int(-99998)
#using -99998 to show difference from undefinied error code. 
    print(f"{lost_msg:^88}")
else:
    sig_deg = 10 * math.log10(p_final/p_initial)
    if 0 > sig_deg > -3:
        sig_stat = "Stable"
        print(f"{"Negligible effect on signal; communications are nominal.":^88}")
    elif -3 >= sig_deg > -10:
        sig_stat = "Acceptable"
        print(f"{"Mild degradation detected; still usable, but may require monitoring.":^88}")
    elif -10 >= sig_deg > -20:
        sig_stat = "Significant"
        print(f"{"Noticeable impact on performance; communication may be unreliable":^88}")
    elif sig_deg <= -20:
        sig_stat = "Critical"
        print(f"{crit_msg:^88}")
    else:
        sig_stat = "Unknown (Error)"
        print(f"{error_msg:^88}")

print("")
print("_ "*44)
print("")
print(f"{"Thus concludes your assignment. I hope my assistance was satisfactory.":^88}\n")
print(f"{"Until next time...":^88}\n")
print("________________________________________________________________________________________\n")
print("The Q.U.A. window on your computer automatically closed.")

# ------------------ Part 5: Beacon Report ----------------------------

# TODO: Print beacon report
#Same method of formatting table as adv01: 50 char long, split those 50 across variables in lines
#note, beacon report line was tricky to figure out using beacon variable, but an imbedded f string
#actually worked how i wanted it to, centering the variable and string at 50 characters.
print("A slip of paper zips out of your printer, showing your newly found beacon data.\n\n")
print("=" * 50)
print(f"|{f'{beacon} Beacon Report':^48}|")
print("=" * 50)
print(f"{"| Technician:":<25}{name:>23} |")
print(f"{"| Identification Number:":<25}{id:>23} |")
print("=" * 50)
print(f"{"| Drift Angle:":<25}{d_angle:>15.2f} Degrees |")
print(f"{"| Drift Status:":<25}{b_status:>23} |")
print("=" * 50)
print(f"{"| Signal Degredation:":<25}{sig_deg:>20.4f} dB |")
print(f"{"| Signal Status:":<25}{sig_stat:>23} |")
print("=" * 50)
print("\n")

# ------------------ Part 6: Closing Narrative ----------------------------

# TODO: Display 2-3 sentences wrapping up the lab story
# Different closing narrative displays depending on the status of the data findings
if b_status == "Undefined" or sig_stat == "Undefined" or sig_stat == "Lost":
    # Closing message for when status is undefined
    print("Unfortunately, your data looks like it's giving errors.")
    print("I don't know how you were hired if you don't know basic trig identities.")
    print("However, it's okay. Everyone makes mistakes. You're still learning :)")
elif b_status == "Excessive" or sig_stat == "Significant":
    # Closing message when status is Excessive
    print("Based on the data from Q.U.A, it doesn't look good.")
    print("You immediately report your findings to the chief and the team is panicking.")
elif b_status == "Elevated" or sig_stat == "Acceptable":
    # Closing messgae when status is Elevated
    print("Based on the data, things may require some monitoring.")
    print("No need to panic, but things are getting a little fishy.")
    print("You report your findings to the chief.")
else:
    # When status is stable
    print("Based of your findings from Q.U.A, everything looks just fine!")
    print("You report your findings to the chief and sit back and enjoy the rest of the day.")

print(f"\n...")
print(f"\nYou gaze at the sky and see a sudden flash of light.")
print(f"You dont think much of it at first, but you realize it was a supernova.")
print(f"Everything is in utter chaos and you dont know what to do.")
print("No pressure, but everyone is going to die if you don't figure this out.")