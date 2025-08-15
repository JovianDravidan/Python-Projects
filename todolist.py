
print("""
=== TO-DO LIST APP ===
1. Add task
2. View tasks
3. Mark task as done
4. View the status of tasks
5. Delete task
6. Exit
""")
tasks = []  # Empty list in which tasks will be appended
status = {

}

instruction = int(input("Choose an option: "))  # User input for the option

while instruction != 6:  # If 6 is entered, the program ends

    match instruction:

        case 1:  # task is appended to the list by validating tasks existence
            print("--- ADD TASK ---")
            taskinp = str(input("Enter a new task: \n>-"))
            while taskinp in tasks:
                taskinp = str(input("\nTask already exists. New task: \n>-"))

            if taskinp not in tasks:
                tasks.append(taskinp)
                status.update({taskinp: "Not Done"})
            print("✅ Task added successfully!\n")

        case 2:  # Prints tasks
            print("\n--- YOUR TASKS ---")
            if len(tasks) == 0:
                print("No tasks available.\n")

            else:
                count = 1
                for task in tasks:
                    print(f"Task {count} = {task}")
                    count = count + 1
                print()


        case 3:  # Allow the user to mark tasks as done

            print("\n--- MARK TASK AS DONE ---")
            if len(status) == 0:
                print("No tasks available to mark its status. Please enter a task.\n")
            else:
                keyindex = int(
                    input("Enter the task's number to mark it as done: \n>-"))
                if keyindex >= 1 and keyindex <= len(tasks):
                    keyname2 = tasks[keyindex-1]
                    status.update({keyname2: "Done"})
                    print("✅ Task marked as done.\n")
                else:
                    print(f"Task {keyindex} doesnt exist.\n")


        case 4:  # Allow the user to view the status of tasks

            print("\n--- TASKS STATUS ---")
            if len(status) == 0:
                print("No task available to show its status. Please enter a task.\n")
            else:
                count2 = 1
                for key, value in status.items():
                    print(f"Task {count2} : {key} | Status : {value}")
                    count2 += 1
            print()

        case 5:  # Delets the task if its avaialable in the list
            
            print("\n--- DELETE TASK ---")
            if len(tasks) == 0:
                print("No task available to delete\n")
            else:
                taskindex = int(input("Which task number to delete: \n>-"))
                if taskindex >= 1 and taskindex <= len(tasks):
                    keyname = tasks[taskindex-1]
                    tasks.pop(taskindex-1)
                    status.pop(keyname)
                    print("✅ Task deleted successfully. Enter option 2 to see your tasks.\n")
                else:
                    print(f"Task {taskindex} doesnt exist.\n")

        case _:
            if instruction < 1 or instruction > 6:  # warning shown if option entered isnt in range
                print("Invalid option\n")

    # user input for option after every case is performed
    instruction = int(input("Choose an option: \n>-"))