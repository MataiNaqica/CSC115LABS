# -*- coding: utf-8 -*-
"""

  Program: CSC115 Lab Adventure 04
 ------------------------------------------------------
  Date:
  
  Partners:
  Name 1: Matai D. Naqica
  Detailed Contributions: Designed and tested all of the functions in part 2 by printing each
  result for each item in the TEST_SIGNALS List as a separate list for each function and comparing 
  them to the descrption of the validity/invalidity in TEST_SIGNALS LIST. 
  Output List For Each Item in TEST_SIGNALS List:

  2a - [True, True, True, True, True, True, True, False]
  2b - ['correct', 'correct', 'short', 'long', 'correct', 'correct', 'correct', 'correct']
  2c - [True, True, True, True, False, True, False, False]
  2d - [True, True, False, False, False, True, True, False]
  2e - [True, True, False, False, True, False, True, False]
  2f - [True, True, False, False, False, False, False, False]

  Name 2: Ben Merkwan
  Detailed Contributions: Created docstrings for all functions in part 2, giving details on their
   usages and purposes. also added some helpful comments in some functions where it may help
   clarify.
   Tweaked is_valid_id function to include more than just Valid or Invalid ID.
   Created the Narrative Elements, as well as the test ID display.
   Made the test id lists, creating 2 lists and a variable to build the proper list, then used
   the same formula to create the other 3 id lists.
    Bug tested, only issue was needing to turn spoofed_ids and corrupted_ids into .join functions 
    to make the text line up nicely. All values lined up as expected.
      
      
  Tips:
    1. Read the entire Lab PDF so you understand what you need to do
    2. Be sure to use comments and follow our coding standards.
        * Enough to explain why you are doing what you are doing.
        * Don't forget Docstrings on EVERY function
    3. Imports and constants appear directly below the header
    4. Use descriptive variable names.  All caps for constants only
    5. Function definitions come right after constants
    6. Use the TEST_SIGNALS to test your functions, make sure it runs with INTERCEPTED_SIGNALS
    7. Don't forget to add your names and contributions
       Include details of who did what, not just "partner 1 did part 1"

      
"""
###################################################################################################
# ------------------ Part 1: Imports and Constants ----------------------------
###################################################################################################
# Imports.  Only import libraries if you are going to use them

# Constants.  Make sure they are ALLCAPS

# 2 valid, 2 invalid, 3 spoofed, 1 corrupt
TEST_SIGNALS = [
    "51234543210",  # VALID: Sector 5 Sum: 30 checksum: 0
    "23891219836",  # VALID: Sector 2 Sum: 46 checksum: 6
    "999999",       # INVALID (too short)
    "4567845678456",# INVALID (too long)
    "91827364505",  # SPOOFED id not mirrored
    "55555555551",  # SPOOFED invalid checksum 0
    "10101010105",  # SPOOFED sectors invalid
    "SIGNAL_TEST"   # CORRUPTED (Non-numeric)
]


INTERCEPTED_SIGNALS = [
    "32243334228", "62345678905", "42998489924", "LYRA__GHOST",   
    "07731013776", "34288387248", "61224642210", "4321", "86734843766", 
    "22424242420", "COMING_4YOU", "93699699638", "5432151234", "04539093542",
    "5555555555555", "14387178346", "C_K_IS_MINE", "4321432143213", "88888888881" 
]


###################################################################################################
# ------------------ Part 2: Function Definitions ----------------------------
###################################################################################################
# TODO: Implement functions with docstrings

# --- Function 2A: is_number Function ---

def is_number(intlist):
   
    """This function reads a list of ID's and checks if they are made up of only numbers, returning 
    a list of bool values based on the check.
    
    Parameters: intlist - list of ID's
    Returns: list of bools that show results of checks
    Example: num_test = is_number(TEST_SIGNALS)
    """
    
    INT_BOOL_RESULTS = [] # Initialize boolean list for if the signal is a number

    for item in intlist: # Loop goes through each item in the signal list
       
        if item.isdigit(): # is.digit determines if signal is a number
            INT_BOOL_RESULTS.append(True) # Appends True into Boolean List if signal is a number
        
        else:
            INT_BOOL_RESULTS.append(False) # Appends False into Boolean List if signal is a number
    
    return INT_BOOL_RESULTS # Returns the new list of boolean values

# --- Function 2B: is_correct_len Function ---

def is_correct_len(lenlist):
    
    """This function reads a list of ID's and checks if they are the correct length for how long
    an ID should be, and returns as either 'long,' 'short,' or 'correct,' based on the item's
    length
    
    Parameters: lenlist - List of ID's
    Returns: List showing if each ID in old list is either too long, short, or the correct len
    Example: len_test = is_correct_len(TEST_SIGNALS)
    """
   
    LEN_RESULTS = [] # Initialize list for correct length

    for item in lenlist: # Loop goes through each item in the signal list
        
        if len(item) > 11: # If signal is greater than 11 characters
            LEN_RESULTS.append('long') # Append 'long' to list
        
        elif len(item) < 11: # If signal is less than 11 characters
            LEN_RESULTS.append('short') # Append 'short' to list
        
        else:
            LEN_RESULTS.append('correct') # Append 'correct' to list if signal is 11 characters
    
    return LEN_RESULTS # Returns the new list of 'long' , 'short' , or 'correct' values

# --- Function 2C: is_valid_sector Function ---

def is_valid_sector(sectorlist):

    """This function reads a list of ID's and checks if they repeat a sector ID in the right digit
    of the ID, and if the same digit is repeated in the second correct spot. 
    
    Parameters: sectorlist - List of ID's
    Returns: list of bools that show result of checks
    Example: sector_test = is_valid_sector(TEST_SIGNALS)
    """

    SECTOR_BOOL_RESULTS = [] # Initailize list of boolean values
    
    VALID_DIGITS = '0123456789' # String of valid sector numbers to compare 1st digit of signal to

    for item in sectorlist: # Loop goes through each item in the signal list
        
        if len(item) >= 6: # If function is 6 or greater characters long, the test will happen
            
            FIRST_CHAR = item[0] # First character of signal
            SIXTH_CHAR = item[5] # Sixth character of signal

            if FIRST_CHAR in VALID_DIGITS: # Determines if first character is a valid digit
            
                # Appends True to boolean list if 1st character equals 6th character
                if FIRST_CHAR == SIXTH_CHAR:
                    SECTOR_BOOL_RESULTS.append(True)
            
                # Appends False to boolean list if 1st charcter doesn't equal 6th character
                else:
                    SECTOR_BOOL_RESULTS.append(False)
        
            # Appends False to boolean list if 1st character is not a valid digit
            else:
                SECTOR_BOOL_RESULTS.append(False)
        
        # Automatically appends False to Boolean List if signal is Less than 6 Characters Long
        else:
            SECTOR_BOOL_RESULTS.append(False)
    
    # Returns the new boolean list
    return SECTOR_BOOL_RESULTS

# --- Function 2D: is_valid_tempid Function ---

def is_valid_tempid(tempidlist):

    """This function reads a list of ID's and checks each one to see if the 4digit tempid is 
    reversed and repeated in the correct location, based on how ID's are generated.
    
    Parameters: tempidlist - List of full ID's (NOT A LIST OF TEMPORARY ID's)
    Returns: list of bools that show result of checks
    Example: tempid_test = is_valid_tempid(TEST_SIGNALS)
    """
    
    TEMPID_BOOL_RESULTS = [] # Initialize boolean list for valid temp id

    for item in tempidlist: # Loop goes through each item in the signal list
       
        # If signal is greater than 10 characters long, the test will take place
        if len(item) > 10:

            ORIGINAL_TEMPID = item[1:5] # The 2nd - 5th charcaters in valid id are the TEMPID
            SECONDARY_TEMPID = item[6:10] # The 7th - 10th characters in valid id are the reverse
            REVERSE_TEMPID = SECONDARY_TEMPID[::-1] # Reverses charcters in secondary id var

            # Appends True to Boolean List if 2nd-5th Characters in the signal Equal the 7th-10th
            # in the signal in Reverse 
            if ORIGINAL_TEMPID == REVERSE_TEMPID:
                TEMPID_BOOL_RESULTS.append(True)
            
            # Appends False to boolean list if otherwise
            else:
                TEMPID_BOOL_RESULTS.append(False)
        
        # Automatically appends False to boolean list if signal is <10 characters long
        else:
            TEMPID_BOOL_RESULTS.append(False)

    # Returns new boolean list of the results
    return TEMPID_BOOL_RESULTS

# --- Function 2E: is_valid_checksum Function ---

def is_valid_checksum(checksumlist):

    """This function reads a list of ID's and checks each one to see if the final digit is the 
    correct checksum of the other values in the ID, to see if ID is made how it should be with 
    said checksum as the final character in ID
    
    Parameters: checksumlist - List of full ID's (NOT a list of checksums)
    Returns: list of bools that show result of checks
    Example: checksum_test = is_valid_checksum(TEST_SIGNALS)
    """

    CHECKSUM_BOOL_RESULTS = [] # Initailize boolean list for valid checksum

    for item in checksumlist: # Loop goes through each item in the signal list
        
        # Appends False if signal is not 11 Characters long
        if len(item) != 11: 
            CHECKSUM_BOOL_RESULTS.append(False)
        
        # Appends False if signal is not all numbers
        elif item.isdigit() != True:
            CHECKSUM_BOOL_RESULTS.append(False)
        
        # Test takes place if otherwise
        else:
            
            SUM_VALUE = 0 # Initailize sum value

            # Goes thorugh first 10 charcters in signal and adds them to the sum value
            for i in range(10):
                
                SUM_VALUE = SUM_VALUE + int(item[i])

            CALC_CHECKSUM = SUM_VALUE % 10 # Checksum is %10 of the sum of first 10 characters
            FINAL_DIGIT = int(item[10]) # Int value of last charcter in signal

            # Appends True if they are equal
            if CALC_CHECKSUM == FINAL_DIGIT:
                CHECKSUM_BOOL_RESULTS.append(True)
            
            # Appends False if they are not equal
            else:
                CHECKSUM_BOOL_RESULTS.append(False)
    
    return CHECKSUM_BOOL_RESULTS # Returns final boolean list of test

# --- Function 2F: is_valid_id Function ---

def is_valid_id(master_list):

    """
    This function reads a list of ID's and runs them through 5 other functions, and takes
    the data from them to give each ID an evaluation on its validity, or what is wrong with it.
    Help functions are available for each function used

    Parameters: master_list - the list of id's that is meant to be analysed
    Returns: List of evaluations based on validity of id's
    Example: id_analysis = is_valid_id(TEST_SIGNALS)
    """
    
    FINAL_RESULTS = [] # Initialize boolean list for test

    # Call all of the previous functions
    NUM_CHECK = is_number(master_list)
    LEN_CHECK = is_correct_len(master_list)
    SECTOR_CHECK = is_valid_sector(master_list)
    TEMPID_CHECK = is_valid_tempid(master_list)
    CHECKSUM_CHECK = is_valid_checksum(master_list)

    # Check if all values are true for previous tests for each index in signal list
    for i in range(len(master_list)):
        
        # Append Valid if signal reads True for previous tests
        if (NUM_CHECK[i] == True and 
            LEN_CHECK[i] == 'correct' and 
            SECTOR_CHECK[i] == True and 
            TEMPID_CHECK[i] == True and 
            CHECKSUM_CHECK[i] == True):
            
            FINAL_RESULTS.append("valid")

        elif NUM_CHECK[i] == False:
            FINAL_RESULTS.append("non-numeric")

        elif LEN_CHECK[i] != 'correct':
            FINAL_RESULTS.append("improper-length")

        elif (LEN_CHECK[i] == 'correct' and
              SECTOR_CHECK[i] == False):
            FINAL_RESULTS.append("invalid-sector")

        elif (LEN_CHECK[i] == 'correct' and
              TEMPID_CHECK[i] == False):
            FINAL_RESULTS.append("invalid-tempid")
        
        elif (NUM_CHECK[i] == True and
              LEN_CHECK[i] == 'correct' and
              CHECKSUM_CHECK[i] == False):
            FINAL_RESULTS.append("invalid-checksum")
        else:
            #if this ever shows up, i can know where the bug came from and fix the lines above,
            #but it should never happen given conditions above should include all possibilities
            FINAL_RESULTS.append("unexpected-error")

    return FINAL_RESULTS # Return the Final Results as a list

###################################################################################################
# ------------------ Part 3: Main Code ----------------------------
###################################################################################################

# ------------------ Part 3A: Opening Narrative ----------------------------
# TODO: simple 5 sentence opening
print("Another few weeks pass, and the vent navigation incident has begun to feel like history.")
print("Q.U.A. begins to alert you at an unusual time, covering your computer with notifications.")
print(f"\n{"_" * 88}\n")
print(f"{"Q.U.A.":^88}\n")
print("There has been detections of forged ID's in the systems, we need employees working to")
print("help detect which ID's are faked.\n")
print("We suspect a rogue ex-halycon contractor, who has been intent on taking over the Q.U.A.")
print("interfaces. Contractor Lyra Tessel has been suspected of these cyberattacks already.\n")
print("I will send you the suspected ID's, try to sort them out. If you are the first employee")
print("to succeed, you will be compensated greatly. Good luck, intern.")
print(f"\n{"_" * 88}\n")
input("Press ENTER To Continue")

# ------------------ Part 3B: Test ID List ----------------------------
# TODO: use functions above to test validity of each given ID
# TODO: create valid_ids, spoofed_ids and corrupted_data lists
id_analysis = is_valid_id(INTERCEPTED_SIGNALS)
#initialize lists and variables before each list is formed
valid_counter = 0 #starts at 0, since indexes also start at 0
valid_index = []
valid_ids = []

for item in id_analysis:
    if item == "valid": #only adds valid_counter when an item is valid
        valid_index.append(valid_counter) 
    valid_counter += 1 #add 1 to counter per step in loop

for item in valid_index: #for each item in the list of index numbers, grab the corresponding
    #value in the original list to create the list of valid id's
    valid_ids.append(INTERCEPTED_SIGNALS[item])
    
valid_ids.sort() #puts in ascending order now that list is build, as requested by instructions.
#same logic of previous list used in following two lists


invalid_counter = 0
invalid_index = []
invalid_ids = []

for item in id_analysis:
    if item == "improper-length":
        invalid_index.append(invalid_counter)
    invalid_counter += 1

for item in invalid_index:
    invalid_ids.append(INTERCEPTED_SIGNALS[item])

invalid_ids.sort()


spoof_counter = 0
spoof_index = []
spoofed_ids = []

for item in id_analysis:
    if item == "invalid-sector" or item == "invalid-tempid" or item == "invalid-checksum":
        spoof_index.append(spoof_counter)
    spoof_counter += 1

for item in spoof_index:
    spoofed_ids.append(INTERCEPTED_SIGNALS[item])

spoofed_ids.sort()


corrupt_counter = 0
corrupt_index = []
corrupted_data = [] #i would go for consistency and do corrupt_ids, however instructions 
#specified certain names, and i decided to follow them

for item in id_analysis:
    if item == "non-numeric":
        corrupt_index.append(corrupt_counter)
    corrupt_counter += 1

for item in corrupt_index:
    corrupted_data.append(INTERCEPTED_SIGNALS[item])
#note, cannot sort non-integer lists as there is no ascending integers.

# ------------------ Part 3C: Display ID stats ----------------------------
# TODO: Display len of each list
# TODO: Display sorted spoofed values
print("\nAfter about 2 hours, youve developed a code to sort sets of given ID's into lists, and")
print("can quickly get through the task you were assigned.\n")
print("You decide to also single out spoofed and corrupted ID's, to see if there is a pattern.\n")
print("You put in a file of 19 potentially fraudulent ID's, and your computer prints out a report")
print("\n")
print(f"{"_"*20:<60}\n{"|"}{"-"*20+"_"*20:>59}")
print(f"|{"|":>59}")
print(f"{"|    Valid IDs:     "}{len(valid_ids):<39}|")
print(f"{"|    Invalid IDs:   "}{len(invalid_ids):<39}|")
print(f"{"|    Spoofed IDs:   "}{len(spoofed_ids):<39}|")
print(f"{"|    Corrupt Data:  "}{len(corrupted_data):<39}|")
print(f"|{"|":>59}")
print(f"{"|    Spoofed IDs:   "}{" ".join(spoofed_ids[0:3]):<39}|")
print(f"{"|                   "}{" ".join(spoofed_ids[3:]):<39}|")
print(f"|{"|":>59}")
print(f"|{"_"*20:<58}|\n{"-"*20+"_"*20:>59}|\n")
# ------------------ Part 3D: Display Corrupted IDs ----------------------------
# TODO: Display corrupted IDs as part of narrative
print("You look at your results, and think thats all, but realize you have not seen the")
print("corrupted data. You turn the paper over and realize its printed on the back.\n")
input("Press ENTER To Flip Over The Paper:")
print(f"\n\n{"_"*20:<60}\n{"|"}{"-"*20+"_"*20:>59}")
print(f"|{"|":>59}")
print(f"|{"|":>59}")
print(f"|{"|":>59}")
print(f"{"|    Corrupt Data:  "}{", ".join(corrupted_data):<39}|")
print(f"|{"|":>59}")
print(f"|{"|":>59}")
print(f"|{"|":>59}")
print(f"|{"_"*20:<59}\n{"-"*20+"_"*20:>60}\n")
print("That seems like quite the concerning find. Its like she knew you were going to find a way")
print("to sort out only the corrupted ID's, and is taunting Halycon.")
input("Press ENTER To Report the data to Q.U.A.:")
# ------------------ Part 3E: Closing Narrative ----------------------------
# TODO: simple 2-3 sentence closing

print("\nYou now show Q.U.A. your results, and submit your document to the program.")
print(f"\n{"_" * 88}\n")
print(f"{"Q.U.A.":^88}\n")
print("These results... are quite interesting intern. You have done an outstanding job,")
print("and you will be compensated with a bonus for being the first employee to complete")
print("this assignment, congradulations.\n")
print("As a reminder, all the data you have seen in confidential, and you may not discuss")
print("what you have seen with any fellow employees.\n")
print(f"{"Thank you for your service":^88}")
print(f"\n{"_" * 88}\n")