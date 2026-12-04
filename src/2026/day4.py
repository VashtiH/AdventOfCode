from utility import file_as_list, file_as_line_without_newlines

# Set this to toggle between test input and puzzle input
test = False

if test:
    file_name = 'input\\day4_test.txt'
else:
    file_name = 'input\\day4.txt'


# Part 1 count
count1 = 0
# Part 2 count
count2 = 0

# Gets the length of the smallest valid instruction that can repeat for the whole line
def get_instruction_count(line):
    # For each possible instruction length...
    for instr_len in range(1, len(line)):
        is_valid = True
        # Loop through each position in the instruction
        for index in range(instr_len):
            # Get all values in the string that would be at the given index if the instruction repeated,
            # and turn them into a set, then remove any '?' characters.  Check that the set length <= 1.
            # This means that all characters will either be the same, '?', or both.
            if not len(set(line[index::instr_len]) - {'?'}) <= 1:
                # If the set contains multiple non-'?' characters, this is not a valid instruction.
                is_valid = False
                break
        # If all checks for this instruction are valid, return the found instruction length.
        if is_valid:
            return instr_len
    # If no valid instruction was found, the only possible instruction is the full length of the line.
    return len(line)

# Read the file into a list of strings
list_of_strings = file_as_list(file_name)
# Read the file into a single line without whitespaces
file_as_line = file_as_line_without_newlines(file_name)

# Loop through each barcode
for line in list_of_strings:
    # Sum the lengths of the smallest valid instructions for each barcode
    count1 += get_instruction_count(line)

# Find the smallest valid instruction for all values as one long barcode
count2 = get_instruction_count(file_as_line)

print('Part 1 answer: ' + str(count1))
print('Part 2 answer: ' + str(count2))