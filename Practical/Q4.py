file_name = input("Enter the name of the file to read: ")

try:
    with open(file_name, 'r') as file:
        contents = file.read()
        print("\nFile Contents:\n")
        print(contents)
except FileNotFoundError:
    print(f"Error: The file '{file_name}' does not exist.")
except Exception as e:
    print(f"An error occurred: {e}")