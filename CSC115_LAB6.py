# -*- coding: utf-8 -*-
"""

  Program: CSC115 Lab Adventure 06C 
 ------------------------------------------------------
  Date:

  Partners:
  Name 1: Matai Naqica
  Detailed Contributions: Designed and tested 2 functions in part 2. I used a seperate python
  file to write scripts that would test the output of each function to make sure they were in
  working order. Also utilized AI to catch any bugs in my code. Improvement 3

  Name 2: Benjamin Merkwan
  Detailed Contributions: Added docstrings to functions in part 2, wrote the absolute essay that is
  the plotline for this lab (have to finish strong and write a peak story). Wrote the game loop and
  tested for all endings, making sure all worked to satisfaction. Changing the empty_map as you 
  select points, the loop itself, tile_guessed conditions, etc. Improvements 1+2. Created log 
  process.
   
      
      
  Tips:
    1. Start early. Come to the Help Sessions if you have problems
    2. Use full Docstrings with description, parameters, returns and example for all functions
    3. Write at least 10 taunts total
    4. Test the functions as you write them.  Do not trust them until tested
    5. Validate your coordinate input
    6. Write your 3 IDEAS at the bottom
      
"""
###################################################################################################
# ------------------ Part 1: Imports and Constants ----------------------------
###################################################################################################
# Imports.  Only import libraries if you are going to use them
import os
import numpy as np
import random


# --- Constants ---


###################################################################################################
# ------------------ Part 2: Function Definitions ----------------------------
###################################################################################################
def read_numpy_data(filename, delim, datatype):
    """
    ---- PROVIDED BY PROFESSOR - DO NOT MODIFY ----
    This function reads data file into a 1D NumPy array of ints

    Parameters: 
        str -> filename
        str -> delim - delimiter character
        str -> datatype
    Return:
        nd array of ints or None if an error occurs
    Example:
        full_map = read_numpy_data(FILENAME, " ", str)
    """
    import os

    # change directory to same as the program save location
    try:
        os.chdir(os.path.dirname(__file__))

    except Exception as e:
        # if error, try Jupyter notebook method
        print(f"   Error: {e}.  Trying Jupyter notebook method")
        
        os.chdir(os.path.dirname(globals()["__vsc_ipynb_file__"]))

    # load data from filename into numpy array
    try:
        array = np.loadtxt(filename, delimiter=delim, dtype=datatype)
        print(f"{filename} successfully read into NumPy array")
    except Exception as e:
        print("Error:", e)
        return None
    else:
        return array
    

# ------------------ Part 2A ----------------------------
# TODO: Add AI function read_text_file from LAB6B here

def read_text_file(file_name):
    """
    Reads file content and strips whitespace.
    Parameters:
        file_name - name of file read
    Returns:
        a tuple of lines, or a blank tuple if the file is missing.
    Example:
        taunts = read_text_file('taunts')
    """
    final_contents = []

    try:
        # We 'try' to open the file. This is standard Python, 
        # as recommended by 'import this'.
        with open(file_name, 'r') as file:
            for line in file:
                # remove spaces and newlines
                clean_line = line.strip()
                # ignore truly empty lines (optional but good practice)
                if clean_line:
                    final_contents.append(clean_line)

    # We catch only the FileNotFoundError (os.error in older contexts)
    except FileNotFoundError:
        print(f"\n   An error occurred [Errno 2] No such file or directory: '{file_name}'")
    
    # Crucial step: Return the list converted to a tuple, even if empty.
    return tuple(final_contents)

# ------------------ Part 2B ----------------------------
# TODO: Add AI function count_adjacent from Lab6B here

def count_adjacent(arr, row, col):
    """
    Given a 2d array, selects a coordinate position and checks surrounding points and counts how 
    many nonzero characters exist.
    Parameters:
        arr - the array used
        row - the row coordinate selected
        col - the column coordinate selected
    Returns:
        count - the number of nonzero characters surrounding the point selected
    Example:
        print(f"The number of mines surrounding {x},{y} is {count_adjacent(myarray, x, y)}.")
    """
    rows, cols = arr.shape
    count = 0

    # Loop over all 8 neighboring positions
    for dr in [-1, 0, 1]:
        for dc in [-1, 0, 1]:
            # Skip the center cell itself
            if dr == 0 and dc == 0:
                continue

            r, c = row + dr, col + dc

            # Check boundaries
            if 0 <= r < rows and 0 <= c < cols:
                if arr[r, c] in ('1', '2'):
                    count += 1

    return count

# ------------------ Part 2C ----------------------------
# TODO: Write function to display map with rows and column numbers

def display_map(map_array):
    """
    Displays the 10x10 map
    
    Parameters:
        map_array (list): The 10x10 2D list representing the game board.
        
    Returns:
        None
    Example:
    display_map(myarray)
    """
    # 1. Print the top column headers
    print("    0 1 2 3 4 5 6 7 8 9")
    print("    -------------------")
    
    # Go through through each row
    for row in range(len(map_array)):
        
        row_string = str(row) + " | "
        
        # Build row content character by character
        for col in range(len(map_array[row])):
            
            # Add the map character and a space to our row string
            row_string = row_string + map_array[row][col] + " "
            
        # Print final row string
        print(row_string)

#------------------ Part 2D ----------------------------
# TODO: Write function to validate row,col

def get_guess():
    """
    Prompts user for coordinate guess
    
    Parameters:
        None
        
    Returns:
        tuple: (row, col) if valid (0-9), otherwise (-1, -1).
    Example:
        guess = get_guess
    """
    # Get input
    user_input = input("Enter your guess as (row, column) coordinates:  ")
    
    # Try to process input
    try:
        # Manually find the comma
        comma_index = -1
        for i in range(len(user_input)):
            if user_input[i] == ",":
                comma_index = i
        
        # If no comma was found, this is invalid
        if comma_index == -1:
            return (-1, -1)
            
        # Slice string into two parts
        row_str = user_input[:comma_index]
        col_str = user_input[comma_index + 1:]
        
        # Convert to ints (except catches non numeric input)
        row = int(row_str)
        col = int(col_str)
        
        # Check bounds of user input
        if 0 <= row <= 9 and 0 <= col <= 9:
            return (row, col)
            
    except ValueError:
        # This runs if int test fails
        return (-1, -1)
        
    # Return for any other logic failures
    return (-1, -1)

#------------------ Part 2E ----------------------------
# TODO: Write function to write to log file

def add_to_log(log_list, message):
    """
    Adds a new event message to game list
    
    Parameters:
        log_list: The list where we are storing our history.
        message: The new text to add.
        
    Returns:
        list: The updated list with the new message included.
    """
    # Use append to add message to the end
    log_list.append(message)
    
    # Return new list
    return log_list

###################################################################################################
# ------------------ Part 3: Main Code ----------------------------
###################################################################################################

# ------------------ Part 3A: Reading Files ----------------------------
full_map = read_numpy_data('sector_map.csv',',',str)
#need to turn the full_map file into an actual 10x10 array, convert string lines into 10 seperate
#items
full_map = np.array([row.split() for row in full_map], dtype=str)
taunts = read_text_file('taunts.txt')
empty_map = np.full(100, '-')
#also needed to turn empty_map array into 10x10, however much easier than full_map
empty_map = np.resize(empty_map, (10,10))

# ------------------ Part 3B: Opening Narrative ----------------------------
# TODO: simple 5 sentence opening
print("On another random day, Q.U.A. appears on your workstation screen.")
print(f"\n{"_" * 88}\n")
print(f"{"Q.U.A.":^88}\n")
print("Hello intern. I have a proposition for you regarding Lyra's capture.\n")
print("There is a section of sector 7 we have narrowed down Lyra's location to.")
print("We are preparing a solo stealth mission to approach and aprehend her.\n")
print("We believe you to be the best fit for the job, given your excellence so far.")
print("As an intern, expect a glowing review given the success of the mission. There are no")
print("risks involved, and you will be compensated greatly. Head to the ship docks, we're waiting")
print(f"\n{"_" * 88}\n")
print("You aren't left with an option to say no, so you head to the ship bay\n")
input("Press enter to continue with the mission: ")
print("No staff are there to greet you, however one ship is open, with Q.U.A. calling from inside")
print("You enter the small ship, and see all the equipent you will need.")
print(f"\n{"_" * 88}\n")
print(f"{"Q.U.A.":^88}\n")
print("We appreciate your cooperation. Strap in, the ship will leave to the location shortly.")
print("I am plugged in to the ships terminal. Take me with you when you reach her ship.")
print(f"\n{"_" * 88}\n\n")
input("Press enter to reach your location: ")
print("You approach the area, and a voice comes through the radio system.\n")
print("LYRA: Your Halycon cloaking device is quite crude, another intern sent after me? Don't")
print("      bother trying to find me, I've set up some suprises in this sector that look real")
print("      similar to my ship. This is your last chance to turn around before its too late.")
print(f"\n{"_" * 88}\n")
print(f"{"Q.U.A.":^88}\n")
print("She's backed into a corner, intern. This is the time we can finally catch her. There is no")
print("option to turn back, for Halycon's sake.")
print(f"\n{"_" * 88}\n")
print("So much for no danger! You sense this could end badly for you.")
print("Your ship's display pops up with a grid, showing the sector you need to explore.")
# ------------------ Part 3C: Game Loop ----------------------------
# TODO: loop through the number of turns, get guess coordinates, display map
ship_health = 100
#used to set up final ending, 
lyra_found = 0
#needed to prevent repeat coordinates
prev_choices = []
#used to make the log files shorter to fit 99char limit
log1 = " - Turns left: "
log2 = " - Health: "
log3 = "% - "
log4 = ' adjacent'
#first line in log outside for loop, since its always the same
with open('log.txt', 'a') as file:
    file.write(f"NEW GAME - Turns left: 10 - Health: {ship_health}%\n")
for i in range(10):
    display_map(empty_map)
    print(f"\n\n Lyra will escape in {10-i} turns.\n")
    #random taunt from list
    print(f"LYRA: '{random.choice(taunts)}'\n")
    
    #infinite loop until a valid guess is outputted
    while True:
        guess = get_guess()
        if guess == (-1,-1):
            print("\n Invalid coordinate, try agian.\n")
        elif guess in prev_choices:
            print("\nYou have alreayd guessed this coordinate, try again.")
        else:
            #now, this coord cant be repeated
            prev_choices.append(guess)
            break
    #find what tile was selected
    tile_guessed = full_map[guess[0], guess[1]]
    
    #Nothing case
    if tile_guessed == "0":
        mine_count = count_adjacent(full_map, guess[0], guess[1])
        print()
        print(f"There are {mine_count} detected anomalies around location ({guess[0]},{guess[1]})")
        print()
        empty_map[guess[0], guess[1]] = mine_count
        #this first line may be redundant, but i do not mind as it works and thats what matters
        with open('log.txt', 'a') as file:
            file.write(f"{guess}{log1}{10-i}{log2}{ship_health}{log3}{mine_count}{log4}\n")
   
    #mine case
    elif tile_guessed == "1":
        ship_health = ship_health - 35
        print("\nAnti-ship mine detected in route, damage iminent\n")
        print(f"{"CRASH!!!":^50}\n")
        print(f"Current hull integrity: {ship_health}%\n")
        empty_map[guess[0], guess[1]] = "X"
        #logging hit:
        with open('log.txt', 'a') as file:
            file.write(f"{guess}{log1}{10-i}{log2}{ship_health}{log3}Decoy hit\n")
    
    #lyra case
    elif tile_guessed == "2":
        print("\nAs you approach the selected location, your sensors pick up a cloacked ship.")
        print("Its Lyra.\n")
        #to initialize ending sequence
        lyra_found = 1
        #can log both turn and success here, since success is inevitable
        with open('log.txt', 'a') as file:
            file.write(f"{guess}{log1}{10-i}{log2}{ship_health}{log3}Lyra Found\n")
            file.write(f"Success: Turns left: {10-i} - Health: {ship_health}%\n")
        break
    
    #ship break case (evaluated after ship damage is taken)
    if ship_health < 0:
        #log the failure here
        with open('log.txt', 'a') as file:
            file.write(f"Failure: Turns left: {10-i} - Health: 0%")
        break
    

# ------------------ Part 3D: Closing Narrative ----------------------------
# TODO: create three closings:
# 1. One for when the turns runs out
# 2. One for when lives run out
# 3. One for when the scientist is found
#first check if the reason loop ended was because ship blew up:
if ship_health < 0:
    print("~"*88)
    print(f"\n{"WARNING! WARNING! HULL BREACH DETECTED. EVACUATE TO LIFEPOD IMMEDIATELY.":^88}\n")
    print("~"*88)
    print("\n You evacuate to the ship's lifepod, with your Q.U.A. data chip. You successfully")
    print("make it to the pod, however there are no S.O.S. signals you can send from the lifepod.")
    print("\nYour fate is left to chance, whether Halycon can find you or not is out of your")
    print("control. Lyra wins, and you are left drifting in a random sector 7 minefield.\n")
#next, check if lyra was found or not
else:
    if lyra_found == 0:
        print("\nYou have run out of time. Lyra is able to detect where you are, and make her escape.")
        print("Before she escapes, she hits your ship with an EMP wave, disabling your electronics.\n")
        print("LYRA: Well well well, Mr. Clarke. You sure got close to catching me. However, just")
        print("      like all the other interns Halycon sends after me, you failed, and will be left")
        print("      to rot, just like the rest. Your best bet is for a junker to find your ship")
        print("      before you run out of backup oxygen, since Halycon wont send anyone looking.")
        print("      Farewell.\n")
        print("With no power, Q.U.A. is unresponsive. Its just you, drifting off in a random sector")
        print("7 minefield, with no way out.\n")
        #Can put log failure here, since there will always be 0 turns left and a failure for this
        with open('log.txt', 'a') as file:
            file.write(f"Failure: Turns left: 0 - Health: {ship_health}%\n")
#finally figured out how to print without a million print commands, hooray!
    elif lyra_found == 1:
        print("""
Time passes...
You are still undetected by Lyra, and get the element of suprise on her. You latch on to 
her ships boarding dock, grab the Q.U.A. module and storm the ship's halls.
              
You reach the head of the ship, and there's Lyra, frantically trying to ready her ship for 
hyperspeed travel.
              
LYRA: Listen, I know you were sent to arrest me, but just know that Halycon used you. 
      They've send countless interns after me, and they've left all for dead. I will give
      you the option to leave Halycon and join me, you have talent. You do not need to be
      a pawn of Halycon.
              """)
        print(f"\n{"_" * 88}\n")
        print(f"{"Q.U.A.":^88}\n")
        print("Do not listen to a cornered snake, intern. Apprehend the suspect, or you will be")
        print("hunted right alongside her.")
        print(f"\n{"_" * 88}\n")
        while True:
            decision = input("Do you take Lyra's offer? (Y/N): ")
            if decision != "Y" and decision != "N":
                print("(psst, thats not an answer. Try again.)")
            else:
                break
        if decision == "Y":
            print("""
You take the Q.U.A. module out of your suit, and smash it into the ground.
Lyra: Good decision. Now, lets get you a history lesson on what Halycon is really about...

The end...
                  """)
        elif decision == "N":
            print("""
You apprehend Lyra, and Q.U.A. sends a signal out to Halycon's supercenter. Shortly, a
large military force storms onto Lyra's ship and takes her away. Before leaving she says,

Lyra: I'll get out, you know. I always do. This whole charade is always pointless.
                  
You return back to your workstation, accept another bonus, and spend the rest of your
internship doing basic busywork. As promised by Q.U.A., your glowing remarks regarding
your time with halycon does look great on your resume.

The end.
                 """)

# ------------------ Part 4: IMPROVEMENTS ----------------------------
# TODO: What are 3 ideas for improvements to the functionality of this lab?
# How difficult would it be to write the code for this?
"""
1. Personally, one thing i believe is that this game kinda sucks to play. Its like playing 
    minesweeper, but you have to hit the mines to win, but hitting too many wrong ones makes you 
    lose. Spamming attempts will eventually lead to a win, but it isnt very satisying. 

    One idea, which would lead to similar lab difficulty/coding process, would be a traditional 
    minesweeper experience, where you have to survive x amount of turns without hitting y amount of
    mines. The explanation lore-wise could be that lyra's location was a trap, and you need to 
    escape the minefield she laid, and after you escape you find her real hideout. That way, you 
    can use the actual logic of minesweeper to avoid the mines, and allow for feasible victory on 
    one's first or second try. likely would want more mines in the file for it, to compensate for 
    difficulty.


2.The log thing didnt make a lot of sense to me, and was a bit confusing. It felt somewhat out
    of place. Maybe thats just a me issue, but getting it to work was a bit of a struggle. Changing
    that somehow or starting with something different could help, but I am not sure how to make it
    better.


3. The AI part of the lab could potentially be hard to understand or misleading, if the AI uses 
more advanced concepts we havent touched on in class. Its hard to pick apart and really understand
conceptually. Maybe having an in-class step-by-step would make it better, or even a standardized
AI-based function that we all use that we developed in class. Could still come into lab 6c with
the functions, but it might make more sense.

"""

