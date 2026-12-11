nums = []

with open("numbers.txt") as file:
    for num in file:
        value = num.rstrip()

        if value == "":
            print("Encountered a empty value")
            continue

        try:
            nums.append(int(value))
        except ValueError:
            print(f"Invalid data encountered: {value}")

print(f"sum of numbers: {sum(nums)}")