from utility import file_as_list

# Set this to toggle between test input and puzzle input
test = False

if test:
    file_name = 'input\\day1_test.txt'
else:
    file_name = 'input\\day1.txt'

# Read the file into the list of strings
list_of_strings = file_as_list(file_name)

# Starting position of the dial
dial = 50
# Part 1 count
count1 = 0
# Part 2 count
count2 = 0

#Start looping through lines
for line in list_of_strings:
    # Get the direction to rotate the dial
    direction = line[:1]
    # Get the number of times the dial is rotated
    rotations = int(line[1:])

    # Part 2: check if the previous combination value was zero
    prev_zero = dial == 0
    # Part 2: add number of full rotations to count
    count2 += rotations // 100

    # Simplify rotation count to ignore full rotations
    rotations = rotations % 100

    # Do the rotations
    if direction == 'R':
        dial += rotations
    elif direction == 'L':
        dial -= rotations

    # Calculate running totals for both parts
    if dial % 100 == 0:
        # Part 1: Count how many times the dial stops at zero
        count1 += 1
        # Part 2: Include the times the dial stops at zero
        count2 += 1
    # Part 2: Count whether the dial goes above 100 (not including full rotations already discarded)
    elif dial > 99:
        count2 += 1
    # Part 2: Count whether the dial passes from positive to negative (but not from zero to negative)
    elif dial < 0 and not prev_zero:
        count2 += 1
        # Set the dial to the appropriate positive number
        combo = dial + 100

    # Ensure the combo is within the appropriate range
    dial %= 100
# End looping through lines

print('Part 1 answer: ' + str(count1))
print('Part 2 answer: ' + str(count2))
