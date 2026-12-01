from utility import file_as_list, get_largest_int_in_string

# Set this to toggle between test input and puzzle input
test = False

if test:
    file_name = 'input\\day3_test.txt'
else:
    file_name = 'input\\day3.txt'

# Accepts a string to check and number of digits to get from it
def battery_joltages(l, battery_num):
    # Start searching at beginning of string
    index = 0
    # Add each digit to the final string
    full_num = ''

    # Iterates over substrings, starting from 0:(end - digits to get) to (index of previous largest):end
    for i in range(battery_num, 0, -1):
        # gets the largest digit in range and its index, stores index in variable outside loop
        index, largest = get_largest_int_in_string(l, index, len(line) + 1 - i)
        # Adds the largest digit in range to the string of digits
        full_num += str(largest)

    # Returns the digit string
    return int(full_num)

# Read the file into the list of strings
list_of_strings = file_as_list(file_name)

# Part 1 count
count1 = 0
# Part 2 count
count2 = 0

# Number of digits for Part 1
part1_num = 2
# Number of digits for Part 2
part2_num = 12

for line in list_of_strings:
    # The algorithm is the same for both parts, except the number of digits changes
    count1 += battery_joltages(line, part1_num)
    count2 += battery_joltages(line, part2_num)

print('Part 1 answer: ' + str(count1))
print('Part 2 answer: ' + str(count2))
