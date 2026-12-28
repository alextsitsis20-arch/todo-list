tasks = []

while True:
    command = input("add, list, remove or quit: ").strip().lower()
    
    if command == "add":
        tasks.append(input("Task: "))
    elif command == "list":
        for number, task in enumerate(tasks, start=1):
            print(number, task)
    elif command == "remove":
        number = input("Task number: ")
        if number.isdigit() and 1 <= int(number) <= len(tasks):
            tasks.pop(int(number) - 1)
        else:
            print("No task with that number")        
    elif command == "quit":
        break
    else:
        print("Unknown command")