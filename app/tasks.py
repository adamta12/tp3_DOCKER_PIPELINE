tasks=['task1','task2']

def add_task(task):
    tasks.append(task)
    return tasks

def get_tasks():
    return tasks

def delete_task(task):
    tasks.remove(task)