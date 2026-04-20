from Enums.gender import Gender
from Enums.task_and_relationship import Relationship
from search.get_in_laws import InLaws
from Enums.task_and_relationship import Relationship
from models.relationship_models import SisterInLaw,BrotherInLaw
from abc import ABC

class GetInLaws(ABC):

    def get_names(self):
        pass

class GetSisterInLaw(GetInLaws):

    def __init__(self, family_tree: dict, name: str, person_data: dict):
        """
        Initialize the GetSisterInLaw class
        :param family_tree: represents the family tree
        :param name: represents the target name in the family tree
        :param person_data: represents the person data of the target name in the family tree
        """
        self.family_tree = family_tree
        self.name = name
        self.person_data = person_data

    def get_names(self) -> SisterInLaw | None:
        """
            - A method for getting a list sister-in-law

            Attributes :
                in_law_gender (str): hold the gender of the target in_laws
                siblings_target_gender (str): holds the gender of the target siblings
                sister_in_law (list): holds the return value from searching sister-in-law

            Behavior :
                - calls get_in_laws with the family_tree, name, person_data, in_law_gender and siblings_target_gender
                - return relationship search result with SisterInLaw data type validation
        """
        try:
            in_law_gender : str = Gender.female.value
            siblings_target_gender : str = Gender.male.value
            sister_in_law : list | None = InLaws(self.family_tree, self.name, self.person_data, in_law_gender, siblings_target_gender).get_in_laws()
            return SisterInLaw(result=sister_in_law)
        except Exception as e:
            print(f'Error in getting sister-in-law: {e}')


class GetBrotherInLaw(GetInLaws):

    def __init__(self, family_tree: dict, name: str, person_data: dict):
        """
        Initialize the GetBrotherInLaw class
        :param family_tree: represents the family tree
        :param name: represents the target name in the family tree
        :param person_data: represents the person data of the target name in the family tree
        """
        self.family_tree = family_tree
        self.name = name
        self.person_data = person_data

    def get_names(self) -> BrotherInLaw | None:
        """
        - A method for getting a list brother-in-law

        Attributes :
            in_law_gender (str): hold the gender of the target in_laws
            siblings_target_gender (str): holds the gender of the target siblings
            data (list): holds the return value from the searching brother-in-law

        Behavior :
            - calls get_in_laws with the family_tree, name, person_data, in_law_gender and siblings_target_gender
                - return relationship search result with BrotherInLaw data type validation
        """
        try:
            in_law_gender : str = Gender.male.value
            siblings_target_gender : str = Gender.female.value
            brother_in_law : list | None = InLaws(self.family_tree, self.name, self.person_data, in_law_gender, siblings_target_gender).get_in_laws()
            return BrotherInLaw(result=brother_in_law)
        except Exception as e:
            print(f'Error Encountered on Getting Brother In Law: {e}')


class GetInLawsFactory:
    @staticmethod
    def execute(relationship, family_tree:dict, name:str, person_data:dict) -> list | None:
        result: list | None = None
        if relationship == Relationship.sister_in_law.value.lower():
            result = GetSisterInLaw(family_tree, name, person_data).get_names().result
        if relationship == Relationship.brother_in_law.value.lower():
            result = GetBrotherInLaw(family_tree, name, person_data).get_names().result
        return result
