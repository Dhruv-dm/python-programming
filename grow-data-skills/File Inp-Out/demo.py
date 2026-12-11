st = "1,45,98,63,2"
num = ""

for i in range(len(st)):
    if st[i] == ",":
        print(num)
        num = ""
    else:
        num += st[i]
