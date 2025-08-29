        # 🔹 Challenge: Create a program that reads a text file, processes its content, and writes the results to a new file.

        # 📌 Task Requirements:
        # Create a file called input.txt and write at least five lines of text into it.
        # Write a Python script to:
        # Read the contents of input.txt.
        # Count the number of words in the file.
        # Convert all text to uppercase.
        # Write the processed text and the word count to a new file called output.txt.
        # Print a success message once the new file is created.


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
            print("You have successfully created your output file")
    except:
        print("There was an error creating your output file")
    finally:
        out_file.close()
