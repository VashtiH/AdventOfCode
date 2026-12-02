from utility import file_as_list
from collections import Counter

# Set this to toggle between test input and puzzle input
test = False

if test:
    file_name = 'input\\day1_test.txt'
else:
    file_name = 'input\\day1.txt'

# Part 1 count
count1 = 1
# Part 2 count
count2 = 1

# Read the file into the list of strings
list_of_strings = file_as_list(file_name)

# Count how many instances of each value are in the list
count = Counter(list_of_strings)

# Find the 3 most/least common values
top_three = count.most_common(3)
bottom_three = count.most_common()[:-3-1:-1]

# Multiply the most common values together
for key, value in top_three:
    count1 *= int(key)

# Multiply the least common values together
for key, value in bottom_three:
    count2 *= int(key)

print('Part 1 answer: ' + str(count1))
print('Part 2 answer: ' + str(count2))
