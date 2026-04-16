from search.get_sons_or_daughters import SonsOrDaughters
from models.relationship_models import Sons
from Enums.gender import Gender

class GetSons:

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

    def get_sons(self) -> Sons | None:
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