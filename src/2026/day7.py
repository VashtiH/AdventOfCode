from utility import file_as_list
from fractions import Fraction
import more_itertools
import z3

# Set this to toggle between test input and puzzle input
test = False

if test:
    file_name = 'input\\day7_test.txt'
    # Setting test search value to 'SHOVEL' since 'X' doesn't exist
    search_value2 = 'SHOVEL'
else:
    file_name = 'input\\day7.txt'
    search_value2 = 'X'

# Part 1 count
count1 = ""
# Part 2 count
count2 = ""

search_value1 = 'SHOVEL'

# Initialize the Z3 solver
solver = z3.Solver()
# Initialize the location dictionary
locations = {}

# Creates or returns location dictionary objects with Z3-appropriate associated X, Y values
def get_or_create(loc):
    # If the provided location doesn't already exist in the location dictionary...
    if loc not in locations:
        # Set this location to have X and Y dictionary values that Z3 can solve
        locations[loc] = (z3.Real(f'{loc}_x'), z3.Real(f'{loc}_y'))
    # Returns the location from the dictionary
    return locations[loc]

# Read the file into a list of strings
list_of_strings = file_as_list(file_name)

# For each line in the list...
for line in list_of_strings:
    # Split the line with spaces as the delimiter
    split_line = line.split()
    # The designated location is the first value in the split line
    location = split_line[0]
    # If the line contains the word 'at', it will be in the format 'A is at x, y'
    if 'at' in line:
        # Get the x, y values from the split string
        x, y = split_line[-1].split(',')

        # Get or create the location
        target = get_or_create(location)

        # Sets the location x, y values to equal the given x and y
        solver.add(target[0] == x)
        solver.add(target[1] == y)
    # If the line contains the word 'from', it will be in the format 'A is +x, -y from B'
    elif 'from' in line:
        # Get the x, y values from the split string
        x, y = split_line[-3].split(',')

        # Get or create the locations
        target = get_or_create(location)
        source = get_or_create(split_line[-1])

        # Sets the target x, y values to equal the given x, y distances from B
        solver.add(target[0] == (source[0] + x))
        solver.add(target[1] == (source[1] + y))
    # If the line contains the word 'between', it will be in the format 'A is between B and C'
    elif 'between' in line:
        # Get or create the locations
        target = get_or_create(location)
        loc1 = get_or_create(split_line[-3])
        loc2 = get_or_create(split_line[-1])

        # Sets the target x, y values to be exactly the midpoint between the other two locations
        solver.add(target[0] == ((loc1[0] + loc2[0]) / 2))
        solver.add(target[1] == ((loc1[1] + loc2[1]) / 2))

# Run the Z3 checks.  If everything is solvable...
if solver.check() == z3.sat:
    # Create a new Z3 model
    model = solver.model()

    # Evaluate for the x, y coordinates for the desired locations
    count1 = str(model.evaluate(locations[search_value1][0])) + ',' + str(model.evaluate(locations[search_value1][1]))
    count2 = str(model.evaluate(locations[search_value2][0])) + ',' + str(model.evaluate(locations[search_value2][1]))

print('Part 1 answer: ' + str(count1))
print('Part 2 answer: ' + str(count2))