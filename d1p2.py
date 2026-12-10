#file = open("d1-input-sample.txt", "r", encoding="utf-8")
file = open("d1-input.txt", "r", encoding="utf-8")

number_count_map = {} # { number: count}

for line in file:
    line = line.strip()  # Removes trailing newline (\n) and extra whitespace
    #print(line)
    line = int(line)
    # Check if number is in map
    if line not in number_count_map:
        number_count_map[line] = 1 # first occurence
    else:
        # number exists in list
        counter = number_count_map[line]
        counter +=1
        number_count_map[line] = counter
#print(number_count_map)

# Sort top 3 by value
sorted_dict = sorted(number_count_map, key=number_count_map.get, reverse=True)[-3:]
print(sorted_dict)

# Extract keys and multiply 
keys_list = list(sorted_dict)
answer = 0
for key in keys_list:
    if answer == 0:
        answer += key # first occurence
    else:
        answer *= key
print(answer)