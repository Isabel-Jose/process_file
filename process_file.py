def process_file():
    try:
        filename = input("Enter the name of the file to read: ")

        with open(filename, "r", encoding="utf-8") as file:
            content = file.read()

        modified_content = content.upper()

        with open("modified_file.txt", "w", encoding="utf-8") as file:
            file.write(modified_content)

        print("✅ Modified file successfully created: modified_file.txt")

    except FileNotFoundError:
        print("❌ Error: file not found. Please check the filename.")
    except PermissionError:
        print("❌ Error: you do not have permission to read this file.")
    except Exception as e:
        print(f"❌ An unexpected error occurred: {e}")

process_file()
