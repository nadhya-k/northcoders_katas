b = 'text with two spaces'
new_word_no_spaces = ''


spaces_indexes = []


for i in range (len(b)):
    if b[i] == ' ':
        spaces_indexes.append(i)
        
print(spaces_indexes)

c = b.replace(' ', '')
print(c)

for j in range (len(c)):
    if j%2 == 0:
        new_word_no_spaces += c[j].upper()
    else:
        new_word_no_spaces += c[j].lower()

d = new_word_no_spaces
print(d)

updated_space_indexes = []

for k in range(len(spaces_indexes)):
    updated_space_index = spaces_indexes[k] - k
    updated_space_indexes.append(updated_space_index)

print (updated_space_indexes)
