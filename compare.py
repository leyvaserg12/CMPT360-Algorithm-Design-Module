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

# inputs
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
print("Baseline vs. Optimized Alogrithm\n")

print("Baseline result:", baseline_result)
print("Optimized result:", faster_result)

print("\nBaseline time:", baseline_time, "seconds")
print("Optimized time:", faster_time, "seconds\n")


# compare minimum cactus counts: they should return the same value if everything was implemented correctly correctly

if baseline_result is not None and faster_result is not None:
    if baseline_result[1] == faster_result[1]:
        print("Both algorithms found the same minimum cactus count.")
    else:
        print("Error: The algorithms returned different cactus counts.")

elif baseline_result is None and faster_result is None:
    print("Neither algorithm found a valid solution.")

else:
    print("Error: The algorithm results are inconsistent (disagreement)")


