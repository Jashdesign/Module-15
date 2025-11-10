file_name = input("Enter the name of the file to write to: ")

num_lines = int(input("How many lines do you want to write? "))

with open(file_name, 'w') as file:
    for i in range(num_lines):
        line = input(f"Enter line {i+1}: ")
        file.write(line + "\n")

print(f"{num_lines} lines have been written to '{file_name}'.")