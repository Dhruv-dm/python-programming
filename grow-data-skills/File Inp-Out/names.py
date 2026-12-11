with open("names.txt","a") as file:
    name = "Tony"
    file.write(name)

with open("names.txt") as file:
    data = file.readlines()
    print(data)