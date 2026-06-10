#Write a Python program to find the symmetric difference between two sets.
# Define the two sets
set1 = {1, 2, 3, 4}
set2 = {3, 4, 5, 6}
# Find the symmetric difference
symmetric_difference = set1 ^ set2
print("Symmetric difference of the two sets:", symmetric_difference)
set3=set1.symmetric_difference(set2)
print("Symmetric difference of the two sets using method:", set3)