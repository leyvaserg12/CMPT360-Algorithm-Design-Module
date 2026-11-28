"""
Course: CMPT 360 - Design Algorithm Module
Option 4: Cover

Optimized: Cactus Subset Exhaustive Search

Find a subset of sprinklers that waters every orange tree
while minimizing the number of distinct cacti watered.

Optimization: Enumerate subsets of cacti instead of subsets
of sprinklers to improve performance when there are fewer
cacti than sprinklers.

Name: Serg Leyva
NSID: djk832
Student Number: 11317827
"""

from itertools import combinations

def get_coverage(O, C, S, R):
    """
    Get the orange tree and cacti covered by each sprinkler.

    Parameters:
        O: list of orange tree coordinates
        C: list of cactus coordinates
        S: list of sprinkler coordinates
        R: sprinkler radius

    Returns: two lists containing the orange and cactus coverage of each sprinkler.
    """

    orange_coverage = []
    cactus_coverage = []

    # check each sprinkler
    for i in range(len(S)):

        # spinkler interval 
        left = S[i] - R[i]
        right = S[i] + R[i]

        orange = []
        cacti = []

        # check which orange trees are covered
        for j in range(len(O)):
            if left <= O[j] <= right:
                orange.append(j)

        # check which cacti are covered
        for j in range(len(C)):
            if left <= C[j] <= right:
                cacti.append(j)

        # store the coverage
        orange_coverage.append(orange)
        cactus_coverage.append(cacti)

    return orange_coverage, cactus_coverage

def check_sprinkler(selected, cactus_coverage):
    """
    Check which sprinkler can be used based on the cacti we have selected to allow water.

    Instead of checking every combination of sprinklers (like in our baseline), we check
    different combinations of cacti. This function finds which sprinklers can be turned on
    without watering any cacti outside of our selected group. 

    We will then check if these sprinklers can water all orange trees. This will help us
    find the smallest group of cacti needed to be watered. 


    Parameters:
        selected: list of allowed cacti indices allowed to be watered
        cactus_coverage: list of cactus coverage for each sprinkler

    Returns: list of sprinklers that can be used.
    """

    valid_sprinklers = []

    # check each sprinkler
    for i in range(len(cactus_coverage)):
        valid = True

        # check each cactus watered by the current sprinkler
        for cactus in cactus_coverage[i]:

            if cactus not in selected:
                valid = False
                break

        # save sprinkler if it only waters selected cacti
        if valid:
            valid_sprinklers.append(i)

    return valid_sprinklers

def check_oranges(valid_sprinklers, orange_coverage, O):
    """
    Check if the selected sprinkler covers all trees. 

    This function cehcks whether every orange tree can be watered using the sprinklers
    returend from check_sprinklers().

    Instead of calculating the watering interval => we can use the orange covered that 
    was already calculated.

    Parameters:
        valid_sprinklers: indices of sprinklers that can be used
        orange_coverage: list of orange coverage for each sprinkler
        O: list of orange tree positions

    Returns: True if all orange trees can be watered, False otherwise   
    """

    # check each orange tree
    for i in range(len(O)):
        covered = False

        # check each valid sprinkler to see if it covers the current orange tree
        for sprinkler in valid_sprinklers:
            if i in orange_coverage[sprinkler]:
                covered = True
                break

        # return FAlse if an orange tree is not covered by any valid sprinkler
        if not covered:
            return False

    return True

def best_cover(O, C, S, R):
    """
    Find the best sprinkler combination by checking cactus combinations.

    Instead of checking every sprinkler combination (like our baseline), we will check groups
    of cacti, starting with the smallest group.

    For each group we find which sprinklers can be used and check if they can water every orange
    tree. 

    Parameters:
        O: list of orange tree positions
        C: list of cactus positions
        S: list of sprinkler positions
        R: list of sprinkler ranges

    Returns: None Prints the best sprinkler combination and cactus count.
    """

    # calculate the coverage for each sprinkler
    orange_coverage, cactus_coverage = get_coverage(O, C, S, R)

    # check cactus combinations from smallest to largest
    for size in range(len(C) + 1):

        for selected in combinations(range(len(C)), size):

            # find which sprinkler can be used
            valid_sprinklers = check_sprinkler(selected, cactus_coverage)

            # check if the sprinklers cover all orange trees
            valid = check_oranges(valid_sprinklers, orange_coverage, O)

            if valid:
                # get the actual spinkler positions
                positions = []

                for i in valid_sprinklers:
                    positions.append(S[i])

                print("\nBest Sprinkler Combination:")

                if positions:
                    print("Sprinklers:", *positions)

                else:
                    print("Sprinklers: None")

                print("Minimum cactus count:", size)

                return

    # if no valid combination is found
    print("No valid sprinkler combination found.")

##################### main ######################
"""

O = [2, 6, 11]
C = [1, 4, 8, 14]
S = [3, 7, 12]
R = [2, 2, 1]

orange_coverage, cactus_coverage = get_coverage(O, C, S, R)

# find the coverage for each sprinkler
for i in range(len(S)):
    print(f"\nSprinkler {i + 1}:")
    print("Orange indices:", orange_coverage[i])
    print("Cactus indices:", cactus_coverage[i])

# test which sprinklers can be used (indices)
selected = [0, 1, 2]

valid_sprinklers = check_sprinkler(selected, cactus_coverage)

print("\nValid sprinkler indices:", valid_sprinklers)

# display the actual sprinkler positions
print("Valid sprinkler positions:")
for i in valid_sprinklers:
    print(S[i])

# check if the valid sprinklers cover all orange trees
valid = check_oranges(valid_sprinklers, orange_coverage, O)

print("\nAll orange trees watered:", valid)
"""

# tesing best cover function to find the best cover 
# test 1: 
print("Test 1:")

O = [2, 6, 11]
C = [1, 4, 8, 14]
S = [3, 7, 12]
R = [2, 2, 1]

best_cover(O, C, S, R)

# test 2:
print("\nTest 2:")

O = [2, 6]
C = [1, 4, 8]
S = [3, 5, 7]
R = [2, 3, 2]

best_cover(O, C, S, R)

# Test 3: 
print("\nTest 3:")

O = [2, 8]
C = [5, 12]
S = [2, 8]
R = [1, 1]

best_cover(O, C, S, R)

# test 4:

print("\nTest 4:")

O = [2]
C = [1, 4]
S = []
R = []

best_cover(O, C, S, R)