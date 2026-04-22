from abc import ABC, abstractmethod
from Enums.task_and_relationship import Task


class TaskInfo:
    def __init__(self):
        self.tasks = {}

    def add_task(self, task_name:str, value:str):
        self.tasks[task_name] = value

class TaskInfoBuilder(ABC):
    @abstractmethod
    def build_task_name(self, task_name:str):
        pass

    @abstractmethod
    def build_name(self, name:str):
        pass

    @abstractmethod
    def build_child_name(self, child_name:str):
        pass

    @abstractmethod
    def build_gender(self, gender:str):
        pass

    @abstractmethod
    def build_relationship(self, relationship:str):
        pass

    @abstractmethod
    def get_task_info(self):
        pass

class ConcreteTaskBuilder(TaskInfoBuilder):
    def __init__(self):
        self.tasks = TaskInfo()

    def build_task_name(self, task_name:str):
        self.tasks.add_task("task", task_name)

    def build_name(self, name:str):
        self.tasks.add_task("name", name)

    def build_child_name(self, child_name:str):
        self.tasks.add_task("child_name", child_name)

    def build_gender(self, gender:str):
        self.tasks.add_task("gender", gender)

    def build_relationship(self, relationship:str):
        self.tasks.add_task("relationship", relationship)

    def get_task_info(self):
        return self.tasks

class Builder:
    try:
        def __init__(self, task_builder:TaskInfoBuilder):
            self.task_builder = task_builder

        def construct_task(self):
            with open('input_value.txt') as input_data:
                task_info: list = input_data.read().split()
                self.task_builder.build_task_name(task_info[0])
                self.task_builder.build_name(task_info[1])
                task_list: list = [t.value for t in Task]
                if task_info[0] in task_list:
                    if task_info[0].lower() == Task.ADD_CHILD.value.lower():
                        self.task_builder.build_child_name(task_info[2])
                        self.task_builder.build_gender(task_info[3])
                    if task_info[0].lower() == Task.GET_RELATIONSHIP.value.lower():
                        self.task_builder.build_relationship(task_info[2])
    except Exception as e:
        print(e)

class GetTask:

    @staticmethod
    def get_task():
        concrete_task_builder = ConcreteTaskBuilder()
        task_builder = Builder(concrete_task_builder)
        task_builder.construct_task()
        return concrete_task_builder.get_task_info().tasks
