def logger(func):
    def wrapper(self, task):
        print("Starting operation...")
        func(self,task)
        print("Operation completed!")
    return wrapper
class Task:
    def __init__(self, name, priority, completed=False):
        self.name = name
        self.completed = completed
        self.priority = priority
    def __str__(self):
        return f"{self.name} | Priority: {self.priority} | Completed: {self.completed}"
    def __gt__(self, other):
        return self.priority > other.priority
    def __eq__(self,other):
        return self.name == other.name
    def complete(self):
        self.completed = True
class TaskManager:
    def __init__(self):
        self.tasks = []
    @logger
    def add_task(self, task):
        self.tasks.append(task)
    @logger
    def remove_task(self, task):
        self.tasks.remove(task)
    def show_tasks(self):
        for i in self.tasks:
            print(i)
    def incomplete_tasks(self):
        for x in self.tasks:
            if x.completed == False:
                yield x
manager = TaskManager()

while True:
    z = input("===== TASK MANAGER =====\n1. Add task\n2. Remove task\n"
          "3. Show all tasks\n4. Complete task\n5. Show incomplete tasks\n6. Exit\n\nChoose an option:")
    if z == "1":
        b = input("Task name: ")
        y = int(input("Priority #: "))
        task = Task(b,y)
        manager.add_task(task)
    elif z == "2":
        b = input("Task name: ")
        for x in manager.tasks:
            if b == x.name:
                manager.remove_task(x)
                break
    elif z == "3":
        manager.show_tasks()
    elif z == "4":
        n = input("Task Name: ")
        for x in manager.tasks:
            if x.name == n:
                x.complete()
                break
    elif z == "5":
        for i in manager.incomplete_tasks():
            print(i)
    elif z == "6":
        break