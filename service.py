from tasks.task import Task


def int_validated_input():
    while True:
        try:
            data = int(input("=> "))
            return data
        except:
            print("Please enter only numbers! ")


def add_task_object(manager):
    new_task = Task(
        title=input("title = "),
        due_date=input("due_date = ")
    )
    res = manager.add_task(new_task)
    print(res.get("message"))


def show_task(manager):
    id = int_validated_input()
    task = manager.get_task_by_id(id)
    print(f"""
        id: {task.id},
        title: {task.title},
        due_date: {task.due_date}
        is_completed: {task.is_completed}
    """)

    
def show_all_tasks(manager):
    for task in manager.task_list:
        print(f"id: {task.id}, title: {task.title}, due_date: {task.due_date}, is_completed: {task.is_completed}")



    
def complete_task_service(manager):
    id = int_validated_input()
    task = manager.complete_task(id)
    print(task.get("message"))


def delete_task_service(manager):
    id = int_validated_input()
    task = manager.delete_task(id)
    print(task.get("message"))