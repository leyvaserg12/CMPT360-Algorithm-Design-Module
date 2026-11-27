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

# check which orange trees and cacti each sprinkler waters
for i in range(len(S)):
    left = S[i] - R[i]
    right = S[i] + R[i]

    print("\nSprinkler", i + 1)

    # Check orange trees
    print("Orange trees watered:")
    for orange in O:
        if orange >= left and orange <= right:
            print(orange)

    # Check cacti
    print("Cacti watered:")
    for cactus in C:
        if cactus >= left and cactus <= right:
            print(cactus)