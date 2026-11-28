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


def best_cover(O, C, S, R):
    """
    Find the sprinkler combination that waters all orange trees
    while watering the fewest cacti.

    Parameters:
        O: List of orange tree positions.
        C: List of cacti positions.
        S: List of sprinkler positions.
        R: List of sprinkler radii.

    Return: Tuple containing the selected sprinkler indices and the minimum number of cacti watered. 
            Return None if no valid combination is found.
    """

    best_combination = None
    min_cacti = float('inf')

    # Loop through all possible combination sizes
    for size in range(len(S) + 1):

        # Generate combinations using sprinkler indices
        for selected in combinations(range(len(S)), size):

            # Check if all orange trees are watered
            valid = check_oranges(selected, O, S, R)

            # Count cacti only if the combination is valid
            if valid:
                cacti_count = count_cacti(selected, C, S, R)

                # Update the best combination if fewer cacti are watered
                if cacti_count < min_cacti:
                    min_cacti = cacti_count
                    best_combination = selected

    # return the best combination and cactus count
    if best_combination is not None:
        return best_combination, min_cacti

    # otherwise no valid combination found
    return None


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

if __name__ == "__main__":

    print("Cover Algorithm (Baseline):\n")

    O = [2, 6, 11]
    C = [1, 4, 8, 14]
    S = [3, 7, 12]
    R = [2, 2, 1]

    result = best_cover(O, C, S, R)

    # print input
    print("Input:")
    print("O:", O)
    print("C:", C)
    print("S:", S)
    print("R:", R)

    # print result
    print("\nResult:")

    # check if result is valid
    if result is not None:
        # ie. result[0] = selected, result[1] = min_cacti
        selected, min_cacti = result

        # get the actual sprinkler positions
        positions = []

        for i in selected:
            positions.append(S[i])

        print("Best Sprinkler Combination:")
        print("Sprinklers:", *positions)
        print("Minimum cactus count:", min_cacti)

    else:
        print("No valid sprinkler combination found.")
