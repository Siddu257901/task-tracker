def load_tasks():
    try:
        with open("tasks.txt", "r") as f:
            return f.readlines()
    except:
        return []

def save_tasks(tasks):
    with open("tasks.txt", "w") as f:
        f.writelines(tasks)

def show_tasks(tasks):
    if not tasks:
        print("No tasks")
    else:
        for i, task in enumerate(tasks):
            print(i+1, task.strip())

def add_task(tasks):
    task = input("Enter task: ")
    tasks.append(task + "\n")
    save_tasks(tasks)

def delete_task(tasks):
    show_tasks(tasks)
    num = int(input("Enter number: "))
    if 0 < num <= len(tasks):
        tasks.pop(num-1)
        save_tasks(tasks)

def main():
    tasks = load_tasks()

    while True:
        print("\n1.Show 2.Add 3.Delete 4.Exit")
        choice = input("Choose: ")

        if choice == "1":
            show_tasks(tasks)
        elif choice == "2":
            add_task(tasks)
        elif choice == "3":
            delete_task(tasks)
        elif choice == "4":
            break
        else:
            print("Invalid")

main()