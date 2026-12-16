b = 'text with two spaces'
new_word_no_spaces = ''


spaces_indexes = [] # list to print location of spaces in original word b


for i in range (len(b)):
    if b[i] == ' ':
        spaces_indexes.append(i) # update list to add location of space in original word b
        
print(spaces_indexes) # prints list of values corresponding to space location in original word b

c = b.replace(' ', '') # removes space from original word b and assign word with no spaces to variable c
print(c)

for j in range (len(c)): # loop through c to alternate case
    if j%2 == 0:
        new_word_no_spaces += c[j].upper() # set character to upper case
    else:
        new_word_no_spaces += c[j].lower() # set character to lower case

d = new_word_no_spaces # assign variable d to new word with alternating upper and lower case characters
print(d)

updated_space_indexes = [] # new list specifying where space needs to be introduced in new word with alternating characters and no spaces

for k in range(len(spaces_indexes)): # loop for shifting back location of spaces
    updated_space_index = spaces_indexes[k] - k
    updated_space_indexes.append(updated_space_index)

print (updated_space_indexes)
