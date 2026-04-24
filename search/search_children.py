from search.search_path import SearchPath
from search.validation import Validation
from search.search_gender import GetGender
from Enums.gender import Gender

class GetChildrenThroughMother:
    """Get Children Directly if the person is a Female"""
    @staticmethod
    def get_children_through_mother(person_data: dict) -> dict | None:
        """TODO : """
        try:
            children: list | None = None
            if Validation().has_children(person_data):
                children = person_data["Children"]
            return children
        except Exception as e:
            print(f'Error on get_all_your_parent_children:{e}')

class GetChildrenData:

    def __init__(self, family_tree: dict, name: str, person_data: dict):
        self.family_tree = family_tree
        self.name = name
        self.person_data = person_data

    def get_children_data(self) -> dict | None:
        if GetGender.get_gender(self.person_data) == Gender.female.value:
            children : dict | None = GetChildrenThroughMother.get_children_through_mother(self.person_data)
        else:
            partner : dict = self.family_tree
            if Validation().has_partner(self.person_data):
                partner_name = list(self.person_data["Partner"].keys())[0]
                partner = self.person_data["Partner"][partner_name]
            else:
                path = SearchPath().find_path(self.family_tree, self.name)
                if path[-2] == "Partner":
                    for key in path[:-2]:
                        partner = partner[key]
            children : dict | None = GetChildrenThroughMother.get_children_through_mother(partner)
        return children
