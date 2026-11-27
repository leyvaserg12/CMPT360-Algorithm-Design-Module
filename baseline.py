"""
Course: CMPT 360 - Design Algorithm Module
Option 4: Cover

Baseline: Brute Force (Exhaustive Search)

Find a subset of sprinklers that waters every orange tree 
while minimizing the number of distinct cacti watered

Name: Serg Leyva
NSID: djk832
Student Number: 11317827
"""

from itertools import combinations

def generate_combinations(S):
    """
    Generate all possible combination of sprinklers.

    
    Parameters:
        S : list of positions of sprinklers

    Returns: None. Prints every possible combination of sprinklers.
    """

    print("\nPossible combinations of sprinklers:")

    # loop through all sprinklers to get all possible combination
    for size in range(len(S) + 1):

        # generate all combinations of the current size
        for selected in combinations(S, size):
            if selected:
                print("Sprinkers:", *selected)

            else:
                print("Sprinkers: None")



def check_coverage(O, C, S, R):
    """
    Check which orage trees and cacti are watered by each sprinkler.

    Parameters:
        O : list of positions of orange trees
        C : list of positions of cacti
        S : list of positions of sprinklers
        R : list of watering radius of each sprinkler
    
    Returns: None. Prints the coeverage of each sprinkler.
    """
    for i in range(len(S)):
        left = S[i] - R[i]
        right = S[i] + R[i]

        # Store the positions covered by this sprinkler
        oranges = []
        cacti = []

        for orange in O:
            if left <= orange <= right:
                oranges.append(orange)

        for cactus in C:
            if left <= cactus <= right:
                cacti.append(cactus)

        # Display the results
        print(f"\nSprinkler {i + 1}:")

        if oranges:
            print("Orange trees watered:", *oranges)
        else:
            print("Orange trees watered: None")

        if cacti:
            print("Cacti watered:", *cacti)
        else:
            print("Cacti watered: None")


# variables
O = [2, 6, 11]      # orange tree position
C = [1, 4, 8, 14]   # cactus position
S = [3, 7, 12]      # sprinkler position
R = [2, 2, 1]       # watering radius of each sprinkler

# print input
print("Orange Trees:", O)
print("Cacti:", C)
print("Sprinklers:", S)
print("Radii:", R)

# calcuate the watering intveral for each sprinkler
print("\nSprinkler Coveage:")

for i in range(len(S)):
    # get the position and radius of the current sprinkler
    position = S[i]
    radius = R[i]

    # Display the interval
    print(f"Sprinkler {i + 1}: [{position - radius}, {position + radius}]")

# check which orange trees and cacti each sprinkler waters => call check_coverage()
check_coverage(O, C, S, R)

generate_combinations(S)