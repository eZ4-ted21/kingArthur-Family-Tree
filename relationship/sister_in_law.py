from Enums.gender import Gender
from search.get_in_laws import InLaws
from models.relationship_models import SisterInLaw

class GetSisterInLaw:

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

    def get_sister_in_law(self) -> SisterInLaw | None:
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
