from service import *
from tasks.task import Task
from tasks.manager import TaskManager


task_manager = TaskManager()
while True:
    choice = input("""
    1: add task
    2: get task by id
    3: show all tasks
    4: complete task
    5: delete task
    6: exit          
    
    """)
    match choice:
        case '1':
            add_task_object(task_manager)
        case '2':
            show_task(task_manager)
        case '3':
            show_all_tasks(task_manager)
        case '4':
            complete_task_service(task_manager)
        case '5':
            delete_task_service(task_manager)
        case '6':
            break
        case _:
            print("Invalid input")