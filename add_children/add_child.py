from search.validation import Validation
from search.search_gender import GetGender
import json
from search.search_path import SearchPath
from Enums.gender import Gender
from Enums.task_status import TaskStatus
from models.add_child_model import ChildModel

class AddChild:
    def __init__(self,family_tree : dict, name : str, person_data: dict, child_name : str, child_gender : str):
        """
        Initialize the AddChild class
        :param family_tree: represents the family tree
        :param name: represents the target name in the family tree
        :param person_data: represents the person data of the target name in the family tree
        :param child_name: the name of the child to be added in the family tree
        :param child_gender: the gender of the child to be added in the family tree
        """
        self.family_tree = family_tree
        self.name = name
        self.person_data = person_data
        self.child_name = child_name
        self.child_gender = child_gender

    def able_to_add_child(self) -> bool:
        """
        Checks if the target person can add child to the family tree
        :return: Boolean
        """
        path = SearchPath().find_path(self.family_tree, self.name)
        if (GetGender.get_gender(self.person_data) == Gender.female.value
            and (Validation.has_partner(self.person_data)
                 or path[-2] == 'Partner')
        ):
            return True
        return False

    def add_child(self):
        """
        Adds a new child to the family tree
        :return: None
        """
        new_child = ChildModel.model_validate({self.child_name: {"Gender": self.child_gender}})

        if self.able_to_add_child():
            if not Validation.has_children(self.person_data):
                self.person_data["Children"] = {}
            self.person_data["Children"].update(new_child.model_dump())
            print(TaskStatus.child_added.value)

        else :
            print(TaskStatus.child_addition_failed.value)

        with open("./tree.json", "w") as f:
            json.dump(self.family_tree, f, indent=4)


