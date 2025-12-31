from .task import *

class TaskManager:
    def __init__(self):
        self.task_list = []
    def add_task(self, task):
        self.task_list.append(task)
        
        return {
                "status": 200,
                "message": "Task created successfully!"
            }
    
    def get_task_by_id(self, task_id):
        for task in self.task_list:
            if task.id == task_id:
                return task
    
    def get_all_tasks(self):
        return self.task_list
    
    def complete_task(self, task_id):
        task = self.get_task_by_id(task_id)
        if task:
            task.is_completed = True
            return {
                "status": 200,
                "message": "Task completed successfully!"
            }
        return {
            "status": 404,
            "message": "Not Found!"
        }
    def delete_task(self,task_id):
        task=self.get_task_by_id(task_id)
        if task:
            self.task_list.remove(task)
            return {
                "status": 204,
                "message": "Task deleted successfuly!"
            }
        return {
            "status": 404,
            "message": "Not Found!"
        }