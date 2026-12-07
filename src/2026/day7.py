from utility import file_as_list
from fractions import Fraction
import more_itertools
import z3

# Set this to toggle between test input and puzzle input
test = False

if test:
    file_name = 'input\\day7_test.txt'
else:
    file_name = 'input\\day7.txt'

# Part 1 count
count1 = ""
# Part 2 count
count2 = ""

def get_or_create(n):
    if n not in locations:
        locations[n] = (z3.Real(f'{n}_x'), z3.Real(f'{n}_y'))

    return locations[n]

list_of_strings = file_as_list(file_name)

search_value1 = 'SHOVEL'
search_value2 = 'X'

solver = z3.Solver()

locations = {}
for line in list_of_strings:
    line = line.split()
    location = line[0]
    if 'at' in line:
        coords = tuple(map(int, line[-1].split(',')))

        d = get_or_create(location)

        solver.add(d[0] == coords[0])
        solver.add(d[1] == coords[1])
    elif 'from' in line:
        a, b = line[-3].split(',')

        target = get_or_create(location)
        source = get_or_create( line[-1])

        solver.add(target[0] == (source[0] + a))
        solver.add(target[1] == (source[1] + b))

    elif 'between' in line:
        target = get_or_create(location)
        start = get_or_create(line[-3])
        end = get_or_create(line[-1])

        solver.add(target[0] == ((start[0] + end[0])/2))
        solver.add(target[1] == ((start[1] + end[1])/2))

    else:
        raise ValueError

assert solver.check() == z3.sat

model = solver.model()

X_x, X_y = get_or_create(search_value1)
count1 += str(model.evaluate(X_x)) + ',' + str(model.evaluate(X_y))

X_x, X_y = get_or_create(search_value2)
count2 += str(model.evaluate(X_x)) + ',' + str(model.evaluate(X_y))

print('Part 1 answer: ' + str(count1))
print('Part 2 answer: ' + str(count2))