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

def generate_combinations(O, C, S, R):
    """
    Generate all sprinkler combinations and check their validity.

    Parameters:
        O: List of orange tree positions.
        C: List of cacti positions.
        S: List of sprinkler positions.
        R: List of sprinkler radii.

    Return:
        None. Prints each combination and whether it is valid.
    """

    print("\nPossible combinations of sprinklers:")

    # keep track of the best combination
    best_combination = None
    min_cacti = float('inf')

    # Loop through all possible combination sizes
    for size in range(len(S) + 1):

        # Generate combinations using sprinkler indices
        for selected in combinations(range(len(S)), size):

            # Check if all orange trees are watered
            valid = check_oranges(selected, O, S, R)

            # count cacti if the combinaation is valid
            if valid:
                cacti_count = count_cacti(selected, C, S, R)

                # update the best combination if fewer cacti are watered
                if cacti_count < min_cacti:
                    min_cacti = cacti_count
                    best_combination = selected

            # Get the positions of selected sprinklers
            positions = []

            for i in selected:
                positions.append(S[i])

            # Display the combination and its validity
            if positions:
                print("Sprinklers:", *positions, end=" ")
            else:
                print("Sprinklers: None", end=" ")

            # check if valid or not => if valid display the cactus water count
            if valid:
                print(f"- Valid | Cacti watered:", cacti_count)
            else:
                print("- Invalid")

    # display the best combination (ie. fewest cacti watered, but ALL oranges watered)
    if best_combination is not None:

        best_positions = []

        for i in best_combination:
            best_positions.append(S[i])

        if best_positions:
            print("Sprinklers:", *best_positions)

        else:
            print("Sprinklers: None")

        print("Minimimum cacti watered:", min_cacti)


def check_oranges(selected, O, S, R):
    """
    Check if a combination of sprinklers covers all orange trees.

    Parameters:
        selected: selected sprinkers
        O: list of positions of orange trees
        S: list of positions of sprinklers
        R: list of watering radius of each sprinkler

    Return: true if ALL orange trees are covered by the selected sprinklers, false otherwise.
    """

    # check each orange tree
    for orange in O:
        watered = False

        # check each selected sprinkler
        for i in selected:

            # sprinkler interval
            left = S[i] - R[i]
            right = S[i] + R[i]
            
            # check if orange is within the watering interval
            if left <= orange <= right:
                watered = True
                break

        # if orange tree is not watered, the combination is invalid
        if not watered:
            return False

    return True

def count_cacti(selected, C, S, R):
    """
    Count the number of cacti that were watered by the selected sprinklers.


    Parameters:
        selected: selected sprinkers
        C: list of positions of cacti
        S: list of positions of sprinklers
        R: list of watering radius of each sprinkler

    Return: number of cacti that are watered by the selected sprinklers.
    """

    count = 0

    # check each cactus

    for cactus in C:
        watered = False

        # check each selected sprinkler
        for i in selected:

            # sprinkler interval
            left = S[i] - R[i]
            right = S[i] + R[i]

            # check if cactus is within the watering interval
            if left <= cactus <= right:
                watered = True
                break

        if watered:
            count += 1

    return count

##################### main ######################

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

generate_combinations(O, C, S, R)