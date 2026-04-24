from search.search_gender import GetGender
from search.search_children import GetChildrenData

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
            children_data : dict = GetChildrenData(self.family_tree, self.name, self.person_data).get_children_data()
            if isinstance(children_data, dict):
                children : list = list(children_data.keys())
                if len(children) > 0:
                    sons_or_daughters = [ch for ch in children if GetGender.get_gender(children_data[ch]) == gender]
            return sons_or_daughters
        except Exception as e:
            print(e)