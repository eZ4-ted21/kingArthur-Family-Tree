from search.search_aunt_or_uncle import AuntOrUncle
from Enums.task_and_relationship import Relationship
from models.relationship_models import MaternalAunt, MaternalUncle , PaternalAunt, PaternalUncle

from abc import ABC

class GetAuntOrUncle(ABC):
    def get_names(self):
        pass

class GetMaternalAunt(GetAuntOrUncle):
    def __init__(self, family_tree:dict, name:str):
        """
        Initialize the GetSisterInLaw class
        :param family_tree: represents the family tree
        :param name: represents the target name in the family tree
        """
        self.family_tree = family_tree
        self.name = name


    def get_names(self) -> MaternalAunt | None:
        """
        - A method for getting a Maternal Aunt relationship

        Attributes :
            relationship (list): holds the relationship list
            data (list): holds the return value from the relationship search

        Behavior :
            - calls get_aunt_or_uncle with the family_tree, name and paternal_uncle relationship
                - return relationship search result with MaternalAunt data type validation
        """
        try:
            relationship : list = Relationship.maternal_aunt.value.lower().split("-")
            data : list | None = AuntOrUncle(self.family_tree, self.name).get_aunt_or_uncle(relationship[0], relationship[1])
            return MaternalAunt(result=data)
        except Exception as e:
            print(f"Error on Getting Maternal Aunt: {e}")


class GetMaternalUncle:
    def __init__(self, family_tree:dict, name:str):
        """
        Initialize the GetSisterInLaw class
        :param family_tree: represents the family tree
        :param name: represents the target name in the family tree
        """
        self.family_tree = family_tree
        self.name = name

    def get_names(self) -> MaternalUncle | None:
        """
        - A method for getting a Maternal Uncle relationship

        Attributes :
            relationship (list): holds the relationship list
            data (list): holds the return value from the relationship search

        Behavior :
            - calls get_aunt_or_uncle with the family_tree, name and paternal_uncle relationship
            - return relationship search result with Maternal Uncle data type validation
        """
        try:
            relationship : list = Relationship.maternal_uncle.value.lower().split("-")
            data : list | None = AuntOrUncle(self.family_tree, self.name).get_aunt_or_uncle(relationship[0], relationship[1])
            return MaternalUncle(result=data)
        except Exception as e:
            print(f"Error on Getting Maternal Uncle: {e}")


class GetPaternalAunt:
    def __init__(self, family_tree:dict, name:str):
        """
        Initialize the GetSisterInLaw class
        :param family_tree: represents the family tree
        :param name: represents the target name in the family tree
        """
        self.family_tree = family_tree
        self.name = name

    def get_names(self) -> PaternalAunt | None:
        """
        - A method for getting a Paternal Aunt relationship

        Attributes :
            relationship (list): holds the relationship list
            data (list): holds the return value from the relationship search

        Behavior :
            - calls get_aunt_or_uncle with the family_tree, name and paternal_uncle relationship
            - return relationship search result with PaternalAunt data type validation
        """
        try:
            relationship : list = Relationship.paternal_aunt.value.lower().split("-")
            data : list | None = AuntOrUncle(self.family_tree, self.name).get_aunt_or_uncle(relationship[0], relationship[1])
            return PaternalAunt(result=data)
        except Exception as e:
            print(f"Error on Getting Paternal Aunt: {e}")


class GetPaternalUncle:
    def __init__(self, family_tree:dict, name:str):
        """
        Initialize the GetSisterInLaw class
        :param family_tree: represents the family tree
        :param name: represents the target name in the family tree
        """
        self.family_tree = family_tree
        self.name = name

    def get_names(self) -> PaternalUncle | None:
        """
        - A method for getting a Paternal Uncle relationship

        Attributes :
            relationship (list): holds the relationship list
            data (list): holds the return value from the relationship search

        Behavior :
            - calls get_aunt_or_uncle with the family_tree, name and paternal_uncle relationship
            - return relationship search result with PaternalUncle data type validation
        """
        try:
            relationship : list = Relationship.paternal_uncle.value.lower().split("-")
            data : list | None = AuntOrUncle(self.family_tree, self.name).get_aunt_or_uncle(relationship[0], relationship[1])
            return PaternalUncle(result=data)
        except Exception as e:
            print(f"Error on Getting Paternal Uncle: {e}")


class GetAuntOrUncleFactory:
    @staticmethod
    def execute(relationship, family_tree:dict, name:str, person_data:dict) -> list | None:
        result: list | None = None
        if relationship == Relationship.maternal_aunt.value.lower():
            result = GetMaternalAunt(family_tree, name).get_names().result
        if relationship == Relationship.maternal_uncle.value.lower():
            result = GetMaternalUncle(family_tree, name).get_names().result
        if relationship == Relationship.paternal_aunt.value.lower():
            result = GetPaternalAunt(family_tree, name).get_names().result
        if relationship == Relationship.paternal_uncle.value.lower():
            result = GetPaternalUncle(family_tree, name).get_names().result
        return result