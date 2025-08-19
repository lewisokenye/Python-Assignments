def file_read_write():
    filename=input("Enter the filename to read: ")

    try:
        with open(filename, "r") as infile:
            content = infile.read()

            word_count = len(content.split())
            modified_text = content.upper()

            output_file = "output.txt"
            with open(output_file, "w") as outfile:
                outfile.write("Modified text : \n")
                outfile.write(modified_text + "\n\n")
                outfile.write(f"Word Count: {word_count}\n")

            print("Success!")

    except FileNotFoundError:
        print("The file does not exist!")
    except PermissionError:
        print("You do not have permission to read this file.")

file_read_write()


