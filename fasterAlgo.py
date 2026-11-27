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

##################### main ######################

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