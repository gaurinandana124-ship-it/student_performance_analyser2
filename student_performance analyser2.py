names = []
marks = []

for i in range(5):
    name = input("Enter name: ")
    names.append(name)

    mark = int(input("Enter mark: "))
    marks.append(mark)


def find_grade(mark):
    if mark >= 90:
        return "A"
    elif mark >= 75:
        return "B"
    elif mark >= 50:
        return "C"
    else:
        return "D"


while True:

    print("\nSTUDENT PERFORMANCE ANALYZER")
    print("1. Display students")
    print("2. Calculate total and average")
    print("3. Find highest mark")
    print("4. Find smallest mark")
    print("5. Display grades")
    print("6. Identify topper")
    print("7. Search student")
    print("8. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        for i in range(len(names)):
            print(names[i], "-", marks[i])

    elif choice == 2:
        s = 0
        for mark in marks:
            s = s + mark

        print("Total marks:", s)
        print("Average marks:", s / len(marks))

    elif choice == 3:
        highest = marks[0]

        for mark in marks:
            if mark > highest:
                highest = mark

        print("Highest mark:", highest)

    elif choice == 4:
        smallest = marks[0]

        for mark in marks:
            if mark < smallest:
                smallest = mark

        print("Smallest mark:", smallest)

    elif choice == 5:
        for i in range(len(marks)):
            print(names[i], marks[i], "Grade:", find_grade(marks[i]))

    elif choice == 6:
        highest = marks[0]

        for mark in marks:
            if mark > highest:
                highest = mark

        for i in range(len(marks)):
            if marks[i] == highest:
                print("Topper:", names[i])

    elif choice == 7:
        search = input("Enter name to search: ")

        if search in names:
            index = names.index(search)

            print(search, "is found")
            print("Mark:", marks[index])
            print("Grade:", find_grade(marks[index]))

        else:
            print(search, "is not found")

    elif choice == 8:
        print("Thank you!")
        break

    else:
        print("Invalid choice")



 