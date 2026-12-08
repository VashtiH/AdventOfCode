from utility import file_as_list
import sys

# Set this to toggle between test input and puzzle input
test = False

if test:
    file_name = 'input\\day8_test.txt'
else:
    file_name = 'input\\day8.txt'


# Part 1 count
count1 = ""
# Part 2 count
count2 = 0

# Gets the position of the previous character
def get_original_pos(extended_length, char_index):
    # Start at first step
    steps = 1
    # While the length of the extended seed is less than the needed character position...
    while extended_length < char_index:
        # Add the current step count to the length
        extended_length += steps
        # Move on to next step
        steps += 1
    # The previous position is: the number of steps (n) + the final length of the seed - the character index - 1
    return steps + extended_length - char_index - 1

# Finds the password for a given starting position
def get_password(start):
    # Initialize the password
    password = ''
    # For each position where a character is needed...
    for position in range(start, start + password_length):
        # While the identified position is outside the length of the starting seed...
        while position > len(seed):
            # Find the previous position of the character from the needed position
            position = get_original_pos(len(seed), position)
        # Add the identified character from the original position to the password
        password += seed[position - 1]
    # Return the password
    return password

# Read the file into a list of strings
list_of_strings = file_as_list(file_name)

# Initialize the necessary values
seed, password_start, password_length = "", 0, 0

# Read the values from the file
for line in list_of_strings:
    # If the line has the word 'Seed', it's the seed
    if "Seed" in line:
        seed = line.split()[-1]
    # If the line has the word 'start', it's the start
    elif "start" in line:
        password_start = int(line.split()[-1])
    # If the line has the word 'length', it's the length
    elif "length" in line:
        password_length = int(line.split()[-1])

# Get the passwords at their respective starting points
count1 = get_password(password_start)
count2 = get_password(password_start + 100000000000000)

print('Part 1 answer: ' + str(count1))
print('Part 2 answer: ' + str(count2))