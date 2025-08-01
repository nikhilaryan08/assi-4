# Task 1: Read a File and Handle Errors

try:
    # Step 1 & 2: Open and read the file
    with open("sample.txt", "r") as file:
        for line in file:
            print(line.strip())  # Print each line without extra newline
except FileNotFoundError:
    # Step 3: Handle file not found error
    print("Error: The file 'sample.txt' does not exist.")
