#TODO: Create a letter using starting_letter.txt 
#for each name in invited_names.txt
#Replace the [name] placeholder with the actual name.
#Save the letters in the folder "ReadyToSend".
    
#Hint1: This method will help you: https://www.w3schools.com/python/ref_file_readlines.asp
    #Hint2: This method will also help you: https://www.w3schools.com/python/ref_string_replace.asp
        #Hint3: THis method will help you: https://www.w3schools.com/python/ref_string_strip.asp

#with open("/Users/calebfinch/Documents/GitHub/UDEMY-Day24/Input/Names/invited_names.txt") as object_names:
with open("Input/Names/invited_names.txt") as file:
    string_names = file.read().splitlines()

    print(string_names)
    # for name in string_names:
    #     print(name)


with open("Input/Letters/starting_letter.txt") as file:
    letter_lines = file.read().splitlines()

    print(letter_lines)
    line1 = letter_lines[0]
    
    for name in string_names:
        new_letter = []
        # print(line1)
        for line in letter_lines:
            if line == letter_lines[0]:
                new_line = line.replace("[name]", name)
                print(new_line)
                new_letter.append(new_line)
            else:
                new_letter.append(line)
        print(new_letter)
        with open(f"Output/ReadyToSend/{name}.txt", "w") as file:
            for line in new_letter:
                file.write(line)
                file.write("\n")

    