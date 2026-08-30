
## Brute force way
word_list = ['apple','banana','grpaes']

comm_prefix = ''

for pos, char in enumerate(word_list[0]):
    flag=True
    for word in word_list:
    
        if char == word[pos]:
            flag=True
        else:
            flag=False
            break
    if flag:
        comm_prefix+=char
    else:
        break
print("Common Prefix is:")
print(comm_prefix)
            