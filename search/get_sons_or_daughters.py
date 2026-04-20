from search.search_gender import GetGender
from search_path import SearchPath
from search.validation import Validation
from search.search_children import GetChildren
from Enums.gender import Gender


class SonsOrDaughters:

    def __init__(self, family_tree, name, person_data):
        """TODO"""
        self.family_tree = family_tree
        self.name = name
        self.person_data = person_data

    def get_sons_or_daughters(self, gender: str) -> list | None:
        """TODO"""
        try:
            sons_or_daughters : list | None = None
            if GetGender.get_gender(self.person_data) == Gender.female.value:
                children : list | None = GetChildren.get_all_your_parent_children(self.person_data)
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
                children : list | None = GetChildren.get_all_your_parent_children(partner)
            if isinstance(children, dict):
                c_list = [cl for cl in list(children.keys())]
                if len(c_list):
                    sons_or_daughters = [al for al in c_list if GetGender.get_gender(children[al]) == gender]
            return sons_or_daughters
        except Exception as e:
            print(e)