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

# Order
waypoints = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}

def distance_between_points(p1, p2):
    if p2 > p1:
        return point - prev_point
    else:
        return (6 - prev_point) + point

# Read the file into the list of strings
program = file_as_line_without_newlines(file_name)

prev_point = 0

for char in program:
    point = waypoints[char]
    count1 += distance_between_points(prev_point, point)
    prev_point = point

prev_point = 0

while len(program) > 0:
    distance = 0
    c = ''
    for char in program:
        point = waypoints[char]
        if distance_between_points(prev_point, point) <= distance:
            continue
        distance = distance_between_points(prev_point, point)
        c = char
        if distance == 6:
            break

    count2 += distance
    prev_point = waypoints[c]
    program = program.replace(c, '', 1)



print('Part 1 answer: ' + str(count1))
print('Part 2 answer: ' + str(count2))
