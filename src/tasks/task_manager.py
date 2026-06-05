def display_tasks(task_list):
    """Displays the list of tasks."""
    print(f"\nDisplaying all tasks is not yet implemented")

def filter_tasks(task_list, keyword):
    """Placeholder for filtering tasks (students will implement)."""
    print(f"\nFiltering for '{keyword}' is not yet implemented.")

def task_generator(task_list, keyword):
    """Placeholder for generator-based filtering (students will implement)."""
    print(f"\nLazy evaluation for '{keyword}' is not yet implemented.")



def filter_tasks(task_list, keyword):
    filtered = [task for task in task_list if keyword.lower() in task.lower()]
    if not filtered:
        print(f"\nNo tasks found for '{keyword}'.")
    else:
        print(f"\nTasks matching '{keyword}':")
        display_tasks(filtered)