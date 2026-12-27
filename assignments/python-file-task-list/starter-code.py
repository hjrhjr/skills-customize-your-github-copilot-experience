def load_tasks(filename):
    """Load non-empty task lines from filename."""
    # If the file does not exist, return an empty list.
    # Otherwise, read each line, remove whitespace, and skip empty lines.
    pass


def save_tasks(filename, tasks):
    """Save each task on its own line in filename."""
    # Write one task per line.
    pass


def add_task(filename, tasks, new_task):
    """Add a non-empty task and save the updated list."""
    # Strip whitespace from new_task.
    # If the task is not empty, add it to tasks and save all tasks.
    # Return the updated task list.
    pass


def display_tasks(tasks):
    """Display tasks with a number before each item."""
    # Print "1. <task>", "2. <task>", and so on.
    pass


def main():
    filename = "tasks.txt"
    tasks = load_tasks(filename)

    new_task = input("Enter a new task: ")
    tasks = add_task(filename, tasks, new_task)

    display_tasks(tasks)


if __name__ == "__main__":
    main()
