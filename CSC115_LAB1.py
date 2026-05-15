# -*- coding: utf-8 -*-
"""

  Program: CSC115 Lab Adventure 01 
 ----------------------------
  Date:1/26/2026

  Partner 1 Name: Ben Merkwan
  Partner 1 Contributions:  Part 1, Part 2, Part 3, first 4 lines of report table on pt4

  Partner 2 Name: Matai Naqica
  Partner 2 Contributions: Q.U.A Report Table, Loading Animation, and Closing Sentences
   
      
      
  Tips:
    1. Read the entire Lab PDF so you understand what you need to do
    2. Be sure to use comments and follow our coding standards.
        * Not too many comments but enough to explain what you are doing.
        * In this first lab I will provide some comments for you to follow
    3. Use descriptive variable names
    4. Display calculations with units
    5. Do not let any lines (code or comments) go past 99 characters wife
    6. Make sure your table output lines up
    7. Rerun the code and test the output with different input values before submitting
    8. DO NOT copy/paste from websites or GenAI.  Do your own work.
      
"""
# Put constants here.  Make sure the variables are ALLCAPS
# good constants are the company name, your university name, the AI name etc



# ------------------ Part 1: Introduction ----------------------------
# TODO: Display a short narrative introducing the situation
# Make it 3-5 sentences
print("Today is your first day at your summer intern position at Halcyon Interstellar, the")
print("manufacturer and maintainer of interstellar beacons across the universe.")
print("In your acceptance message, you were told to come to their nearest facility for your")
print("onboarding paperwork. \n")
print("After an 8 hour drive, you arrive at a large concrete facility, not quite as elegant as")
print("you were expecting.")
print("You head inside and are directed to the HR department, where signs say to scan your")
print("employee ID badge at one of the nearby terminals.")
print("The terminal has a big black screen with green greeting text, a keyboard, a keycard ")
print("reader, and a few green lights.\n")
print("Upon scanning your card the greeting text vanishes, and after a moment the lights start")
print("blinking red for a moment, then go back to green.\n")
print("Text flashes back on the screen.\n")
# ------------------ Part 2: HR System  ----------------------------
# TODO: prompt the user for name, tempID, sector number and planet

print("________________________________________________________________________________________\n")
print(f"{"Welcome to Halycon Interstellar! I am H.I.'s Query Understanding Agent (Q.U.A).":^88}\n")
print(f"{"We are happy to have you on board. Before getting you started, we require some":^88}")
print(f"{"information about you as an applicant.":^88}")
print(f"{"Please Input the following data using the keyboard below the screen.":^88}\n")
print("________________________________________________________________________________________\n")
#intro done, get basic variable info

name = str(input("What is your name?                :"))
tempID = str(input("What is your 4 digit temporary ID?:"))
sector = str(input("What is your sector number? (0-9) :"))
planet = str(input("What is your planet of origin?    :"))

# ------------------ Part 3: Create Employee ID and calculate pay rates  ----------------------------
# TODO: convert 4 digit temporary ID to 11 digit employee ID
# TODO: Calculate pay rates for day, weekend, overtime, subspace and hyperspace

#to shorten fullID line, turning the tempID inverse is its own variable

tempID_inverse = str(tempID[3])+str(tempID[2])+str(tempID[1])+str(tempID[0])

#checkSum calculation (adding first 10 digits) is essentially adding each of first 5 digits *2
checkSum = (2*int(sector)+2*int(tempID[0])+2*int(tempID[1])+2*int(tempID[2])+2*int(tempID[3])) % 10

fullID = str(sector)+str(tempID)+str(sector)+tempID_inverse+str(checkSum)
#now calculate payrates
basePay = int(120)
weekendPay = basePay*1.223
overtimePay = basePay*1.4832
subPay = basePay*0.1167
hyperPay = basePay*0.22712


# ------------------ Part 4: Output Employee HR Report ----------------------------
# TODO: output an HR report with employee information and payrates
# make sure all columns line up
# make sure all columns line up
#40 character wide table, each line needs to add to 40 characters.
#Done by having left align by 20c on label, right aligh by 18, then " |" after variable for last 2c
print(f"\n\n{"HIL Q.U.A. Report":^40}")
print("========================================")
print(f"{'| Name:':<20}{name:>18} |")
print(f"{'| TempID:':<20}{tempID:>18} |")
print(f"{'| Sector:':<20}{sector:>18} |")
print(f"{'| Planet:':<20}{planet:>18} |")
print("========================================")
print(f"{'| Checksum:':<20}{checkSum:>18} |")
print(f"{'| Employee:':<20}{fullID:>18} |")
print("========================================")
print(f"{'| Hourly Compensation Rate':<20}{' ':>12} |")
print(f"{'| Day:':<20}{basePay:>14.1f} cr. |")
print(f"{'| Weekend:':<20}{weekendPay:>14.1f} cr. |")
print(f"{'| Overtime:':<20}{overtimePay:>14.1f} cr. |")
print(f"{'| Subspace Travel:':<20}{subPay:>14.1f} cr. |")
print(f"{'| Hyperspace Travel:':<20}{hyperPay:>14.1f} cr. |")
print("========================================")

# ------------------ Part 5: Closing  ----------------------------
# TODO: Display 2-3 sentences wrapping up the lab story

print("\n\n Q.U.A Says:")
print(f"    Employee ID {fullID} stabalized...")
print("This concludes your Halcyon Interstellar Logistics onboarding...please report to your assigned department.")
print("\n\n================================================================")

print("\n\nThe Q.U.A prints you report on a thin piece of paper and goes blank. \n")
print("You take your report to the chief engineer of the company.\n")
print("You are now ready to begin your summer at CIT!!")