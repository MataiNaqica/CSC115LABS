# -*- coding: utf-8 -*-
"""

  Program: CSC115 Lab Adventure 05 
 ------------------------------------------------------
  Date:
  
  Partners:
  
  Name 1: Matai D. Naqica
  Detailed Contributions: Designed and tested the plot function using simple matplotlib functions.
  Also designed and tested the calculations for the spoofed, invalid, and corrupted rates for
  each of the data sets given.

  For the calculations and plotting, I assigned each category of Bad ID's a value, which would then
  help matplotlib determine how the data should be plotted on the graph.

  Name 2: Benjamin Merkwan
  Detailed Contributions: 
   created docstring for plot_signals function, created the opening text and both sets of ending
   text.
   Tested code against the test values as well as the intended values.
      
"""
###################################################################################################
# ------------------ Part 1: Imports and Constants ----------------------------
###################################################################################################
# Imports.  Only import libraries if you are going to use them

import numpy as np
import matplotlib.pyplot as plt

# --- Constants ---

CORRECT_MIN = 3.60765074  # correct min spoof rate rounded to 8 decimals


###################################################################################################
# ------------------ Part 2: Function Definitions ----------------------------
###################################################################################################

def read_numpy_data(filename):
    """
    ---- PROVIDE BY PROFESSOR - DO NOT MODIFY ----
    This function reads data file into a 1D NumPy array of ints
    Parameter: 
        str -> filename
    Return:
        nd array of ints or None if an error occurs
    Example:
        myarray = read_numpy_data('mydata.raw')
    """
    import os

    # change directory to same as the program save location
    try:
        # works for py files
        os.chdir(os.path.dirname(__file__))
        
    except Exception as e:
        # if error, try Jupyter notebook method
        print(f"   Error: {e}.  Trying Jupyter notebook method")
        
        os.chdir(os.path.dirname(globals()["__vsc_ipynb_file__"]))

    # load data from filename into numpy array
    try:
        array = np.loadtxt(filename, dtype='int')
        print(f"{filename} successfully read into NumPy array")
    except Exception as e:
        print("Error:", e)
        return None
    else:
        return array



# ------------------ Part 2A: plot_signals function ----------------------------
# TODO: write function to plot spoof_rate, invalid_rate, corrupt_rate
# besure to include title, x/y labels, legend, grid 

def plot_signals(spoof_rates, invalid_rates, corrupted_rates):
    """
    Plot the spoofed, invalid, and corrupted rates per sector

    Parameters: 
        spoof_rates : array containing rates of spoofed ID's per sector
        invalid_rates: array containing rates of invalid ID's per sector
        corrupted_rates: array containing rates of corrupted ID's per sector
    Return: 
        Plot of the three rates across all sectors, showing which sectors had more/less of
        each type of error
    Example:
        plot_signals(spoof_rates, invalid_rates, corrupted_rates)
    """

    sectors = np.arange(10) # Orders the sectors from 0-9

    # Plot the rates of the invalid, spoofed, and corrupted data
    plt.plot(sectors, spoof_rates, label='Spoof Rates')
    plt.plot(sectors, invalid_rates, label='Invalid Rates')
    plt.plot(sectors, corrupted_rates, label='Corrupted Rates')

    # Shows the graph with legend, grid, x label, y label, and title
    plt.legend()
    plt.grid(True)
    plt.xlabel("Sector Number")
    plt.ylabel("Rate (%)")
    plt.title("ID Status Rates by Sector")
    plt.show()

###################################################################################################
# ------------------ Part 3: Main Code ----------------------------
###################################################################################################



# ------------------ Part 3A: Opening Narrative ----------------------------
# TODO: simple 5 sentence opening
print("A few days after you submitted your findings on Lyra Tessel's fake ID's, you get another")
print("request from Q.U.A. This time, it is a little different.")
print(f"\n{"_" * 88}\n")
print(f"{"Q.U.A.":^88}\n")
print("Greetings employee. I hope you have been enjoying your bonus from your last assignment.")
print("We are requesting your cooperation regarding further investigation on Lyra Tessel.\n")
print("We have recycled your code in order to analyze a wider array of potentially fake ID's,")
print("likely sourced from Lyra. We want to take this data and find out what sectors contain a")
print("drop in spoofed ID's. We have reason to believe Lyra is too scared to expose her own")
print("location.\n")
print("We would appreciate having you on the team for this, as you already are aware of this " )
print("confidential subject. Your assignment starts now.")
print(f"\n{"_" * 88}\n")
input("Press enter to begin working on the assinment:")
print("\nMany hours go by, and by utilizing what you know about arrays and plotting, you believe")
print("you have a solid lead.\n")
input("Press enter to submit your findings to Q.U.A.:")
print("Your turned in data looks like as follows:\n")

# ------------------ Part 3B: Call the Read Data Function ----------------------------
# TODO: Read sector and status data from raw files using provided read_numpy_data function

sectors = read_numpy_data('sectordata.raw')
status = read_numpy_data('statusdata.raw')

# ------------------ Part 3C: Calculate rates  ----------------------------
# TODO: Count total IDs per sector (0–9) using np.bincount
# Count spoofed, invalid and corrupt IDs per sector using np.bincount
# Compute spoofed, invalid, corrupt rate per sector as a percentage ie: spoofrate = spoofid / total

total_per_sector = np.bincount(sectors) # Bincount counts the total ID's per sector

# These create new lists which contains only the sector number for each category
invalid_sectors = sectors[status == 1] # Invalid Sectors are assigned the value 1 on the plot
spoofed_sectors = sectors[status == 2] # Spoofed Sectors are assigned the value 2 on the plot
corrupt_sectors = sectors[status == 3] # Corrucpt Sectors are assigned the value 3 on the plot

# This counts how many times each sector appears in the new lists with the assigned values
spoof_counts = np.bincount(spoofed_sectors)
invalid_counts = np.bincount(invalid_sectors)
corrupt_counts = np.bincount(corrupt_sectors)

# Calculate the percentage for each rate
spoof_rates = spoof_counts / total_per_sector * 100
invalid_rates = invalid_counts / total_per_sector * 100
corrupt_rates = corrupt_counts / total_per_sector * 100

# ------------------ Part 3D: Plot all 3 rates ----------------------
# TODO: call the function to plot spoofed rate, invalid rate, corrupt rate

plot_signals(spoof_rates, invalid_rates, corrupt_rates)

# ------------------ Part 3E: Display statistics ----------------------
# TODO: display the IDs analyzed and number of spoofed, invalid and corrupt ids
# display the mean, standard deviation, min, min location, max and max location of the spoofed ids

print("\nResults:")
print("_" * 40)
print(f"\nTotal IDs Analyzed: {len(status)}") # Number of ID's analyzed
print(f"Total Spoofed: {np.sum(status == 1)}") # Number of Spoofed ID's
print(f"Total Invalid: {np.sum(status == 2)}") # Number of Invalid ID's
print(f"Total Corrupt: {np.sum(status == 3)}") # Number of Corrupt ID's

min_spoofrate = np.min(spoof_rates) # Minimum Spoof Rate
max_spoofrate = np.max(spoof_rates) # Maximum Spoof Rate
std_dev = np.std(spoof_rates) # Standard Deviation
mean_spoofrate = np.mean(spoof_rates) # Mean of Spoof Rates

# Display the sector number for the min and max spoof rates using np.where
min_spoofrateindex = np.where(spoof_rates == min_spoofrate) # Converts to tuple (array([#]),)
max_spoofrateindex = np.where(spoof_rates == max_spoofrate) # Converts to tuple (array([#]),)

# Retrieve the index number by getting the first number in the first array in the tuple
min_sector = min_spoofrateindex[0][0]
max_sector = max_spoofrateindex[0][0]

# Print the Results

print("\nSpoof Rate Analysis:")
print("_" * 40)
print(f"\nRates By Sector: {np.round(spoof_rates, 2)}") # Data array of spoof rate by sector number
print(f"Mean Spoof Rate: {mean_spoofrate:.2f}%") # Mean spoof rate
print(f"Standard Deviation: {std_dev:.2f}%") # Standard deviation of spoof rate
print(f"Min Spoof Rate: {min_spoofrate:.2f}% in Sector {min_sector}") # Minimum
print(f"Max Spoof Rate: {max_spoofrate:.2f}% in Sector {max_sector}") # Maximum

# ------------------ Part 3F: Closing Narrative ----------------------------
# TODO: check to see if the min spoof rate value is correct and display the
# appropriate simple 2-3 sentence closing
if round(min_spoofrate, 4) == round(CORRECT_MIN, 4):
    print(f"\n{"_" * 88}\n")
    print(f"{"Q.U.A.":^88}\n")
    print(f"Interesting, the drop in spoofing that Lyra is likely hiding in sector {min_sector}.") 
    print("Good work intern.")
    print("It is quite impressive that you can complete assignments that our employees struggle")
    print("with. Either youre a great intern, or our employees suck.\n")
    print("Regardless, due to you, we might be able to catch Lyra. You will be supplied with ")
    print("another bonus for your work. We will request your time if more is needed regarding the")
    print("search for Lyra. Have a good rest of your shift.")
    print(f"\n{"_" * 88}\n")
else:
    print(f"\n{"_" * 88}\n")
    print(f"{"Q.U.A.":^88}\n")
    print("I can pick up some errors in this data, employee. I would suggest going back to your")
    print("workstation and ironing out some bugs in your methodology. Otherwise, we can open this")
    print("assignment up to other employees, and you can return to your normal intern projects.\n")
    print("You are either using the test data, or you made errors. One more chance, intern.")
    print(f"\n{"_" * 88}\n")