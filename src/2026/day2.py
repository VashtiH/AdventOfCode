from utility import file_as_line_without_newlines\

# Set this to toggle between test input and puzzle input
test = False

if test:
    file_name = 'input\\day2_test.txt'
else:
    file_name = 'input\\day2.txt'


# Part 1 count
count1 = 0
# Part 2 count
count2 = 0

# Waypoint order
waypoints = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}

# Calculates the distance between two points by finding the difference
def distance_between_points(p1, p2):
    if p2 > p1:
        return p2 - p1
    else:
        return (6 - p1) + p2


# Read the file into the list of strings
program = file_as_line_without_newlines(file_name)

# Part 1: Start at 'r' (0)
prev_point1 = 0

# Loop through each waypoint in a program
for char in program:
    # Get the mapping for a character from the waypoint list
    point = waypoints[char]
    # Find the distance between the previous point and the current one
    count1 += distance_between_points(prev_point1, point)
    # Set the current point as the previous one
    prev_point1 = point

# Part 2: Start at 'r' (0) again
prev_point2 = 0

# While there are characters left in the program...
while len(program) > 0:
    # Variables to store the next distance/character found
    distance = 0
    c = ''

    # For each waypoint in the program
    for char in program:
        # Get the mapping for a character from the waypoint list
        point = waypoints[char]
        # If the distance from the previous point is less than or equal to the currently-stored distance, don't store
        if distance_between_points(prev_point2, point) <= distance:
            continue
        # If the distance from the previous point is greater, store it
        distance = distance_between_points(prev_point2, point)
        c = char
        # If the distance is the maximum possible distance, break the loop
        if distance == 6:
            break

    # Add the maximum possible distance found to the total distance
    count2 += distance
    # Store the current waypoint
    prev_point2 = waypoints[c]
    # Remove the current waypoint from the program
    program = program.replace(c, '', 1)

print('Part 1 answer: ' + str(count1))
print('Part 2 answer: ' + str(count2))
