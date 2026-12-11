def check_file(file_name):
    try:
        with open(file_name) as f:
            content = f.read()
            return content
    except FileNotFoundError:
        return("File does not exist")

print(check_file("unknown_file.txt"))