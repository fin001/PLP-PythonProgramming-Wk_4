file = open("input.txt", "x")
file.close()
with open("input.txt", "a") as file:
    file.write("Oh! God of all creation \nBless this our land and nation \nJustice be our shield and defender \nMay we dwell in unity \nPeace and liberty \nPlenty be found within our borders.\n\n\n")

with open("input.txt", "r") as file:
    data = file.read()
    word = data.split()
    word_count =+ len(word)
    upper_case = data.upper()
    try:
        with open("output.txt", "w") as out_file:
            out_file.write(upper_case)
            out_file.write(str(word_count))
            print("You have successfully created your output file\n\n")
    except:
        print("There was an error creating your output file\n\n")
    finally:
        out_file.close()

            # Error Handling

fileName = input("Please enter the name of the file with its extension. ")
try:
    with open(fileName,"r") as file:
        data = file.read()
        print(fileName)
except:
    print("File not found. Please check the file name. ")
finally:
    file.close()
