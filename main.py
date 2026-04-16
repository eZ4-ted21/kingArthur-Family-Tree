import json
from search_path import SearchPath
from Enums.task_status import TaskStatus
from Enums.task_and_relationship import Task, Relationship
from add_children.add_child import AddChild
from relationship.sons import GetSons
from relationship.siblings import GetSiblings
from relationship.daughters import GetDaughters
from relationship.brother_in_law import GetBrotherInLaw
from relationship.sister_in_law import GetSisterInLaw
from relationship.maternal_aunt import GetMaternalAunt
from relationship.maternal_uncle import GetMaternalUncle
from relationship.paternal_aunt import GetPaternalAunt
from relationship.paternal_uncle import GetPaternalUncle

def get_family_tree() -> dict:
    """
    Behavior:
        - access family tree JSON file where the King Arthur and Queen Margaret and their family data is stored
        and load it as data.
    :return: data
    """
    with open('tree.json') as family_tree:
        data : dict = json.load(family_tree)
    return data

def get_task_info() -> dict:
    """
    behavior:
        - reads task information from input_value.txt file and re-structure it to a dictionary as task_data
    :return: task_data
    """
    with open('input_value.txt') as input_data:
        task_info : list = input_data.read().split()
        task_data : dict = {"task": task_info[0], "name": task_info[1]}
        if task_data["task"].lower() == Task.ADD_CHILD.value.lower():
            task_data["child_name"] = task_info[2]
            task_data["gender"] = task_info[3]
        if task_data["task"].lower() == Task.GET_RELATIONSHIP.value.lower():
            task_data["relationship"] = task_info[2]
    return task_data

def main():
    try:
        family_tree :dict = get_family_tree()
        input_data : dict = get_task_info()

        person_data : dict= SearchPath().find_person(family_tree, input_data['name'])
        if not person_data:
            print(TaskStatus.person_not_found.value)
        else:
            if input_data['task'].lower() == Task.ADD_CHILD.value.lower():
                AddChild(family_tree, input_data['name'],  person_data, input_data['child_name'], input_data['gender']).add_child()#passed

            if input_data['task'].lower() == Task.GET_RELATIONSHIP.value.lower():
                relationship: str = input_data['relationship']
                result : str|list|None = None

                if relationship.lower() == Relationship.siblings.value.lower(): #passed
                    result = GetSiblings(family_tree, input_data['name']).get_siblings().result

                if relationship.lower() == Relationship.brother_in_law.value.lower(): #passed
                    result = GetBrotherInLaw(family_tree, input_data['name'], person_data).get_brother_in_law().result

                if relationship.lower() == Relationship.son.value.lower(): #passed
                    result = GetSons(family_tree, input_data['name'], person_data).get_sons().result

                if relationship.lower() == Relationship.daughters.value.lower(): #passed
                    result = GetDaughters(family_tree, input_data['name'], person_data).get_daughters().result

                if relationship.lower() == Relationship.sister_in_law.value.lower(): #passed
                    result = GetSisterInLaw(family_tree, input_data['name'], person_data).get_sister_in_law().result

                if relationship.lower() == Relationship.maternal_aunt.value.lower():#passed
                    result = GetMaternalAunt(family_tree, input_data['name']).get_maternal_aunt().result

                if relationship.lower() == Relationship.maternal_uncle.value.lower():#passed
                    result = GetMaternalUncle(family_tree, input_data['name']).get_maternal_uncle().result

                if relationship.lower() == Relationship.paternal_aunt.value.lower():#passed
                    result = GetPaternalAunt(family_tree, input_data['name']).get_paternal_aunt().result

                if relationship.lower() == Relationship.paternal_uncle.value.lower():#passed
                    result = GetPaternalUncle(family_tree, input_data['name']).get_paternal_uncle().result
                if isinstance(result, list):
                    result = ' '.join(result)
                print(result)
    except Exception as e:
        print(e)

if __name__ == "__main__":
    main()