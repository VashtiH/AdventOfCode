from utility import file_as_list, merge_overlapping_intervals, is_value_in_ranges

# Set this to toggle between test input and puzzle input
test = False

if test:
    file_name = 'input\\day5_test.txt'
else:
    file_name = 'input\\day5.txt'

# Read the file into the list of strings
list_of_strings = file_as_list(file_name)

# Part 1 count
count1 = 0
# Part 2 count
count2 = 0

list_of_strings.remove('')

ranges, ids = [], []
for line in list_of_strings:
    if '-' in line:
        start, end = map(int, line.split('-'))
        ranges.append([start, end])
    else:
        ids.append(int(line))

ranges = merge_overlapping_intervals(ranges)

for i in ids:
    if is_value_in_ranges(i, ranges):
        count1 += 1

for r in ranges:
    start, end = r
    count2 += end + 1 - start

print('Part 1 answer: ' + str(count1))
print('Part 2 answer: ' + str(count2))