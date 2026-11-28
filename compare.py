"""
Course: CMPT 360 - Design Algorithm Module
Option 4: Cover

Compare the baseline and optimized algorithms
using the same input and measure their execution times.

Name: Serg Leyva
NSID: djk832
Student Number: 11317827
"""

import time

# importing our cover algorithm from baseline and the optimized version
from baseline import best_cover as baseline_best_cover
from fasterAlgo import best_cover as faster_best_cover

##################### main ######################

print("Baseline vs. Optimized Alogrithm\n")

# original inputs
O = [2, 6, 11]
C = [1, 4, 8, 14]
S = [3, 7, 12]
R = [2, 2, 1]

# baseline algorithm

# record the time for baseline algorithm
start = time.perf_counter()
baseline_result = baseline_best_cover(O, C, S, R)
baseline_time = time.perf_counter() - start

# optimized algorithm

# record the time for optimized algorithm
start = time.perf_counter()
faster_result = faster_best_cover(O, C, S, R)
faster_time = time.perf_counter() - start

# results
print("1. Original Test:")
print("Baseline result:", baseline_result)
print("Optimized result:", faster_result)

print("\nBaseline time:", baseline_time, "seconds")
print("Optimized time:", faster_time, "seconds\n")


# compare minimum cactus counts: they should return the same value if everything was implemented correctly correctly

if baseline_result is not None and faster_result is not None:
    if baseline_result[1] == faster_result[1]:
        print("Both algorithms found the same minimum cactus count.\n")
    else:
        print("Error: The algorithms returned different cactus counts.\n")

elif baseline_result is None and faster_result is None:
    print("Neither algorithm found a valid solution.'n")

else:
    print("Error: The algorithm results are inconsistent (disagreement)\n")


# testing larger inputs

print("2. Larger Tests:")
print("Sprinklers | Baseline (ms) | Optimized (ms) | Same result")

sizes = [5, 10, 15, 20]
repeats = 3

for size in sizes:
    S = [] # sprinkler positions
    R = [] # sprinkler radius

    # generate different sprinkler positions
    for i in range(size):
       # start with the original sprinklers
        S = [3, 7, 12]
        R = [2, 2, 1]

        # add more sprinklers for larger tests
        for i in range(3, size):
            S.append(2 * i + 3)
            R.append(2)


    baseline_time = 0
    optimized_time = 0

    # repeat each test
    for i in range(repeats):

        # run baseline
        start = time.perf_counter()
        baseline_best_cover(O, C, S, R)
        baseline_time += time.perf_counter() - start

        # run optimized
        start = time.perf_counter()
        faster_best_cover(O, C, S, R)
        optimized_time += time.perf_counter() - start

    # calculate average time 
    baseline_time = baseline_time / repeats * 1000
    optimized_time = optimized_time / repeats * 1000

    # compare results
    same_result = False

    if baseline_result is not None and faster_result is not None:
        if baseline_result[1] == faster_result[1]:
            same_result = True

    elif baseline_result is None and faster_result is None:
        same_result = True

    print(size, "|", round(baseline_time, 4), "|",round(optimized_time, 4), "|", same_result)



# test different numbers of cacti

print("\n3. Increase Cactus Count:")
print("Cacti | Baseline (ms) | Optimized (ms) | Same result")
# keep the same sprinklers and orange trees
O = [2, 6, 11]
S = [3, 7, 12]
R = [2, 2, 1]

sizes = [5, 10, 15, 20]
repeats = 3

for size in sizes:

    C = []

    # generate cactus positions
    for i in range(size):
        C.append(i + 1)

    baseline_time = 0
    optimized_time = 0

    # repeat each test 3 times
    for i in range(repeats):

        # run baseline
        start = time.perf_counter()
        baseline_result = baseline_best_cover(O, C, S, R)
        baseline_time += time.perf_counter() - start

        # run optimized
        start = time.perf_counter()
        optimized_result = faster_best_cover(O, C, S, R)
        optimized_time += time.perf_counter() - start

    # calculate average time in milliseconds
    baseline_time = baseline_time / repeats * 1000
    optimized_time = optimized_time / repeats * 1000

    # check if both algorithms return the same answer
    same_result = False

    if baseline_result is not None and optimized_result is not None:
        if baseline_result[1] == optimized_result[1]:
            same_result = True

    elif baseline_result is None and optimized_result is None:
        same_result = True

    # display results
    print(size, "|", round(baseline_time, 4), "|", round(optimized_time, 4), "|", same_result)
