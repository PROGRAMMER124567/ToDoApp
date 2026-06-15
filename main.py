toDo = ['Make a coffee', 'Go to work', 'Make a program', 'Go running']
completed = list()

def showList():
    print("\n" * 10)
    print("To do:")
    if len(toDo) == 0:
        print("All done!")
    for i in range(len(toDo)):
        print(i + 1, ')', toDo[i])
    print('-------------------------------\nCompleted:')

    for item in completed:
        print(item)

def completeTask():
    try:
        finished = int(input("Enter item number you want to complete: "))
        finished -= 1
        completed.append(toDo[finished])
        toDo.pop(finished)
    except ValueError:
        print("Only index of a task is allowed.")
    except IndexError:
        print("Only indexes are allowed!")
    showList()
    options()
def addTask():
    task = input("Enter a new task: ")
    toDo.append(task)
    showList()
    options()
def removeTask():
    task = int(input("Enter index of a task you want to remove: "))
    task -= 1
    confirmation = input("You really want to remove a task!? Print 'YES' to confirm: ")
    try:
        if confirmation == "YES":
            toDo.pop(task)
        else:
            print("\nTask haven't been removed!!!")
    except:
        print("\nTask do not exist!!!")
    print("\n")
    options()
def options():
    showList()
    print("\n")
    while True:
        try:
            option = input("1) DONE TASK, 2) ADD TASK, 3) REMOVE INCOMPLETED TASK, 4) QUIT: ").strip().lower()

            options = {
                "1" : completeTask,
                "2" : addTask,
                "3" : removeTask,
                "4" : quit,
                "done task" : completeTask,
                "add task" : addTask,
                "remove incompleted task" : removeTask,
                "quit" : quit,
                "remove" : removeTask,
                "done": completeTask,
            }
            getOption = options.get(option)
            getOption()
        except TypeError:
            print("Not in the list")


options()