from search.get_aunt_or_uncle import AuntOrUncle
from Enums.task_and_relationship import Relationship
from models.relationship_models import PaternalUncle

class GetPaternalUncle:
    def __init__(self, family_tree:dict, name:str):
        """
        Initialize the GetSisterInLaw class
        :param family_tree: represents the family tree
        :param name: represents the target name in the family tree
        """
        self.family_tree = family_tree
        self.name = name

    def get_paternal_uncle(self) -> PaternalUncle | None:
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
