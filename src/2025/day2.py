from utility import file_as_line_without_newlines, split_string_by_length

# Set this to toggle between test input and puzzle input
test = False

if test:
    file_name = 'input\\day2_test.txt'
else:
    file_name = 'input\\day2.txt'

# Read the file as a string
file_line = file_as_line_without_newlines(file_name)

# Gets all listed ranges
ranges = file_line.split(',')

# Part 1 count
count1 = 0
# Part 2 count
count2 = 0

# Loops through the ranges
for r in ranges:
    # Sets the start and end of each range as int values
    start, end = map(int, r.split('-'))
    # Checks each number in a range
    for num in range(start, end + 1):
        # Gets the number as a string
        num_str = str(num)
        # Breaks each string into substrings of a given length (starting with half the string and going smaller)
        for size in range((len(num_str) // 2), 0, -1):
            # If the string can't be evenly broken up into a substring of this length, it isn't valid
            if len(num_str) % size != 0:
                continue
            # Splits strings into chunks of n length
            sections = split_string_by_length(num_str, size)
            # Starts by assuming all chunks are the same
            same = True
            # For each chunk starting with the second, compare it to the first
            for section in sections[1:]:
                # If a given chunk doesn't equal the first one, the check is failed and can stop
                if sections[0] != section:
                    same = False
                    break
            # If no unequal sections are found, add to counts and stop checking this number
            if same:
                # Part 1: We started with the largest substring (half of the original number string).
                # If the check passed when comparing half of the substring to the other half, add the number to total.
                if len(num_str) / size == 2:
                    count1 += num
                # Part 2: Always add the number to the total if all substrings repeated.
                count2 += num
                break

print('Part 1 answer: ' + str(count1))
print('Part 2 answer: ' + str(count2))
