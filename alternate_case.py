def alternate_case(input_string):

    new_word_no_spaces = ''
    input_string.lower()


    spaces_indexes = [] # list to print location of spaces in original input_string


    for i in range (len(input_string)):
        if input_string[i] == ' ':
            spaces_indexes.append(i) # update list to add location of space in original word b
        
    #print(spaces_indexes) # prints list of values corresponding to space location in original word b

    input_string_spaces_removed = input_string.replace(' ', '') # removes space from original word b and assign word with no spaces to variable c
    # print(string_spaces_removed)

    for j in range (len(input_string_spaces_removed)): # loop through c to alternate case
        if j%2 == 0:
            new_word_no_spaces += input_string_spaces_removed[j].upper() # set character to upper case
        else:
            new_word_no_spaces += input_string_spaces_removed[j].lower() # set character to lower case

    d = new_word_no_spaces # assign variable d to new word with alternating upper and lower case characters
    # print(d)

    updated_space_indexes = [] # new list specifying where space needs to be introduced in new word with alternating characters and no spaces

    for k in range(len(spaces_indexes)): # loop for shifting back location of spaces
        updated_space_index = spaces_indexes[k] - k
        updated_space_indexes.append(updated_space_index)

    # print(updated_space_indexes)

    final_word = ''

    for l,m in enumerate(d): # unpack the string into key-value pairs
    
        if l in updated_space_indexes: # if statement condition to add space before character if the string key matches any number in updated_space_indexes
            n = ' ' + m # assign character with space before it to new variable n
            final_word += n # append this character with space to final word
        else:
            final_word += d[l] # else append string character with no space as it is

    return final_word


def test_input_string_with_two_spaces():
    assert alternate_case("text with two spaces") == "TeXt WiTh TwO sPaCeS"