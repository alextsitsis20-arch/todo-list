tasks = []

while True:
    command = input("add, list or quit: ").strip().lower()

    if command == "add":
        tasks.append(input("Task: "))
    elif command == "list":
        for number, task in enumerate(tasks, start=1):
            print(number, task)
    elif command == "quit":
        break
    else:
        print("Unknown command")