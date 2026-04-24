from search.search_sons_or_daughters import SonsOrDaughters
from models.relationship_models import Daughters, Sons
from Enums.task_and_relationship import Relationship
from Enums.gender import Gender
from abc import ABC

class GetSonsOrDaughters(ABC):

    def get_names(self):
        pass

class GetDaughters(GetSonsOrDaughters):

    def __init__(self, family_tree:dict, name:str, person_data:dict):
        """
        Initialize the GetDaughter class
        :param family_tree: represents the family tree
        :param name: represents the target name in the family tree
        :param person_data: represents the person data of the target name in the family tree
        """
        self.family_tree = family_tree
        self.name = name
        self.person_data = person_data

    def get_names(self) -> Daughters | None:
        """
        - A method for getting a list daughters

        Attributes :
            gender (str): hold the gender of the possible target parent
            daughters (list): holds the return value from searching daughters

        Behavior :
            - calls the method get_sons_or_daughters with the family_tree, name and person data
            - return daughters search result with Daughters data type validation
        """
        try:
            gender : str = Gender.female.value
            daughters : list | None = SonsOrDaughters(self.family_tree, self.name, self.person_data).get_sons_or_daughters(gender)
            return Daughters(result=daughters)
        except Exception as e:
            print(f'Error in get_daughters: {e}')


class GetSons(GetSonsOrDaughters):

    def __init__(self, family_tree:dict, name:str, person_data:dict):
        """
        Initialize the GetSisterInLaw class
        :param family_tree: represents the family tree
        :param name: represents the target name in the family tree
        :param person_data: represents the person data of the target name in the family tree
        """
        self.family_tree = family_tree
        self.name = name
        self.person_data = person_data

    def get_names(self) -> Sons | None:
        """
            - A method for getting a list sons

            Attributes :
                gender (str): hold the gender of the possible target parent
                sons (list): holds the return value from searching sons

            Behavior :
                - calls the method get_sons_or_daughters with the family_tree, name and person data
                - return sons search result with Sons data type validation
        """
        try:
            gender : str = Gender.male.value
            sons : list | None = SonsOrDaughters(self.family_tree, self.name, self.person_data).get_sons_or_daughters(gender)
            return Sons(result=sons)
        except Exception as e:
            print(f'Error encountered get_sons : {e}')


class GetSonsOrDaughtersFactory:
    @staticmethod
    def execute(relationship, family_tree:dict, name:str, person_data:dict) -> list | None:
        result: list | None = None
        if relationship == Relationship.daughters.value.lower():
            result = GetDaughters(family_tree, name, person_data).get_names().result
        if relationship == Relationship.son.value.lower():
            result = GetSons(family_tree, name, person_data).get_names().result
        return result
