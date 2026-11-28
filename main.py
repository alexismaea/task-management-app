from task_manager import TaskManager
from storage import TaskStorage

# Handles user interaction and connects everything
def display_menu():
    print("\n================================")
    print("     TASK MANAGEMENT SYSTEM")
    print("================================")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Update Task")
    print("4. Complete Task")
    print("5. Delete Task")
    print("6. Exit")

def display_tasks(manager):
    tasks = manager.view_tasks()

    if not tasks:
        print("\nNo tasks available.")
    else:
        print("\n--- Your Tasks ---")

        for task in tasks:
            print(task)
            print(f"    Description: {task.description}")

    # Display the task summary
    summary = manager.get_task_summary()

    print("\n--- Task Summary ---")
    print(f"Total Tasks: {summary['total']}")
    print(f"Completed Tasks: {summary['completed']}")
    print(f"Pending Tasks: {summary['pending']}")
    print(f"Completion Rate: {summary['completion_rate']:.2f}%")

def main():
    manager = TaskManager()
    storage = TaskStorage()

    # Load previously saved tasks
    manager.tasks = storage.load_tasks()

    # Continue task IDs from the highest saved ID
    if manager.tasks:
        manager.next_id = max(task.task_id for task in manager.tasks) + 1

    while True:
        display_menu()
        choice = input("\nEnter your choice (1-6): ").strip()

        try:
            if choice == "1":
                title = input("Enter task title: ")
                description = input("Enter task description: ")

                task = manager.add_task(title, description)
                storage.save_tasks(manager.view_tasks())

                print(f"\nTask added successfully: {task}")

            elif choice == "2":
                display_tasks(manager)

            elif choice == "3":
                display_tasks(manager)

                task_id = int(input("\nEnter task ID to update: "))
                title = input("Enter new title (leave blank to keep current): ")
                description = input("Enter new description (leave blank to keep current): ")

                updated_task = manager.update_task(
                    task_id,
                    title=title if title else None,
                    description=description if description else None
                )

                storage.save_tasks(manager.view_tasks())
                print(f"\nTask updated successfully: {updated_task}")
                
            elif choice == "4":
                display_tasks(manager)

                task_id = int(input("\nEnter task ID to complete: "))
                completed_task = manager.complete_task(task_id)

                storage.save_tasks(manager.view_tasks())
                print(f"\nTask completed successfully: {completed_task}")

            elif choice == "5":
                display_tasks(manager)
                task_id = int(input("\nEnter task ID to delete: "))
                deleted_task = manager.delete_task(task_id)

                storage.save_tasks(manager.view_tasks())
                print(f"\nTask deleted successfully: {deleted_task}")

            elif choice == "6":
                print("\nThank you for using the Task Management System!")
                break

            else:
                print(f"\nInvalid choice. Please select an option from 1 to 6.")

        except ValueError as error:
            print(f"\nError: {error}")

        except OSError as error:
            print(f"\nFile error: {error}")

if __name__ == "__main__":
    main()
