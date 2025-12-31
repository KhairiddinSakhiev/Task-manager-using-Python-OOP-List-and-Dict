class Task:
    task_id = 0
    def __init__(self, title, due_date):
        self.title = title
        self.due_date = due_date
        self.is_completed = False
        Task.task_id +=1
        self.id = self.task_id
        
