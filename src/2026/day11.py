from collections import namedtuple

from utility import file_as_list

# Set this to toggle between test input and puzzle input
test = False

if test:
    file_name = 'input\\day11_test.txt'
else:
    file_name = 'input\\day11.txt'


# Part 1 count
count1 = 0
# Part 2 count
count2 = 0

def do_operation(count, e):
    if '<' == e.comp and count >= e.cval:
        return count
    elif '>' == e.comp and count <= e.cval:
        return count

    if '+' == e.op:
        count += e.val
    else:
        count = e.val - count
    return count

# Read the file into a list of strings
list_of_strings = file_as_list(file_name)
starting_value = 2026

Equation = namedtuple('Equation', ['op', 'val', 'comp', 'cval'])
equations = []

for l in list_of_strings:
    line = l.split()
    equations.append(Equation(line[3], int(line[4]) if '+' == line[3] else int(line[2]), line[-2] if 'if' in l else None, int(line[-1]) if 'if' in l else None))

count1 += starting_value
for equation in equations:
    count1 = do_operation(count1, equation)

ranges = [(starting_value,starting_value)]
for e in reversed(equations):
    cur = ranges
    ranges = []
    for start, end in cur:
        if e.comp == '<' and start >= e.cval:
            ranges.append([start, end])
        elif e.comp == '<' and end >= e.cval:
            ranges.append([e.cval, end])
        elif e.comp == '>' and end <= e.cval:
            ranges.append([start, end])
        elif e.comp == '>' and start <= e.cval:
            ranges.append([start, e.cval])

        if e.op == '+':
            start -= e.val
            end -= e.val
        else:
            start, end = e.val - end, e.val - start

        if e.comp == '<' and end < e.cval:
            ranges.append([start, end])
        elif e.comp == '<' and start < e.cval:
            ranges.append([start, e.cval - 1])
        elif e.comp == '>' and start > e.cval:
            ranges.append([start, end])
        elif e.comp == '>' and end > e.cval:
            ranges.append([e.cval + 1, end])
        elif e.comp is None:
            ranges.append([start,end])

    ranges.sort()
    i = 1
    while i < len(ranges):
        if ranges[i - 1][1] + 1 >= ranges[i][0]:
            ranges[i - 1][1] = max(ranges[i - 1][1], ranges.pop(i)[1])
        else:
            i += 1

count2 = sum(end - start + 1 for start, end in ranges)

print('Part 1 answer: ' + str(count1))
print('Part 2 answer: ' + str(count2))