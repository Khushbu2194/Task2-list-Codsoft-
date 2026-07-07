tasks = [] 
def show_tasks():
    if len(tasks) == 0:
        print("\nNo tasks found! Your list is empty.")
    else:
        print("\n----- YOUR TO-DO LIST -----")
        for i in range(len(tasks)):
            print(f"{i+1}. {tasks[i]}")
        print("----------------------------")

def add_task():
    task = input("Enter the task you want to add: ")
    tasks.append(task)
    print(f"Task '{task}' added successfully!")

def update_task():
    show_tasks()
    if len(tasks) == 0:
        return
    num = int(input("Enter task number to update: "))
    if num >= 1 and num <= len(tasks):
        new_task = input("Enter the new task: ")
        tasks[num-1] = new_task
        print("Task updated successfully!")
    else:
        print("Invalid task number!")

def delete_task():
    show_tasks()
    if len(tasks) == 0:
        return
    num = int(input("Enter task number to delete: "))
    if num >= 1 and num <= len(tasks):
        removed = tasks.pop(num-1)
        print(f"Task '{removed}' deleted successfully!")
    else:
        print("Invalid task number!")
while True:
    print("\n===== TO-DO LIST MENU =====")
    print("1. View Tasks")
    print("2. Add Task")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Exit")

    choice = input("Enter your choice (1-5): ")

    if choice == '1':
        show_tasks()
    elif choice == '2':
        add_task()
    elif choice == '3':
        update_task()
    elif choice == '4':
        delete_task()
    elif choice == '5':
        print("Thank you for using To-Do List App. Goodbye!")
        break
    else:
        print("Invalid choice! Please enter a number between 1-5.")