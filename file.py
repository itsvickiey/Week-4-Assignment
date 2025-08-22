def process_file():
    try:
        # Ask user for input file name
        input_file = input("Enter the filename to read: ")

        # Try opening and reading the file
        with open(input_file, "r") as f:
            content = f.read()

        # Modify the content (example: uppercase everything)
        modified_content = content.upper()

        # Create new file name for output
        output_file = "modified_" + input_file

        # Write modified content to new file
        with open(output_file, "w") as f:
            f.write("=== Modified Content ===\n\n")
            f.write(modified_content)

        # Success message
        print(f"✅ Success! Modified file saved as '{output_file}'")

    except FileNotFoundError:
        print("⚠️ Error: The file does not exist. Please check the filename and try again.")
    except PermissionError:
        print("⚠️ Error: Permission denied. You don’t have access to this file.")
    except Exception as e:
        print(f"⚠️ An unexpected error occurred: {e}")


# Run the program
process_file()
