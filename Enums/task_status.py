from enum import Enum

class TaskStatus(Enum):
    person_not_found = 'PERSON_NOT_FOUND'
    child_addition_failed = 'CHILD_ADDITION_FAILED'
    child_added = 'CHILD_ADDED'