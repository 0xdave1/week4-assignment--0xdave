def process_file():
    input_filename = input("Enter the filename to read: ")

    try:
        # Try to open and read the input file
        with open(input_filename, 'r') as infile:
            content = infile.read()
            print("\nOriginal file content:\n")
            print(content)

            # Modify the content (example: convert to uppercase)
            modified_content = content.upper()

        # Create a new filename for the output
        output_filename = "modified_" + input_filename

        # Write the modified content to the new file
        with open(output_filename, 'w') as outfile:
            outfile.write(modified_content)

        print(f"\nModified content written to '{output_filename}' successfully.")

    except FileNotFoundError:
        print("Error: File not found. Please check the filename and try again.")
    except PermissionError:
        print("Error: You don't have permission to read this file.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

# Run the function
process_file()
